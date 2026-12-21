import re
import unittest
from pathlib import Path

SRC = Path(__file__).resolve().parents[2] / "src" / "caredaily"


class TestNoDoubleEncodedJson(unittest.TestCase):
    """`RestAdapter` passes `ep_json` to `requests` as `json=`, which encodes it.

    A string passed there (for example `json.dumps(body)`) is sent as a quoted
    JSON string instead of an object. Pre-encoded bodies belong in `ep_data`.
    """

    def test_no_api_method_passes_a_json_string_as_ep_json(self):
        pattern = re.compile(r"ep_json\s*=\s*json\.dumps\(")
        offenders = [
            f"{path.relative_to(SRC)}:{lineno}"
            for path in sorted(SRC.rglob("*.py"))
            for lineno, text in enumerate(path.read_text().splitlines(), start=1)
            if pattern.search(text)
        ]
        self.assertEqual(offenders, [])


if __name__ == "__main__":
    unittest.main()
