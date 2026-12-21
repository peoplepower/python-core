# Plan: update python-core to server API v68

Status: implemented on branch `api-spec-v68` on 2026-12-21, not committed yet. The external knowledge bundle update (step 6, `services/zendesk.md`) is still open.
Decisions carried over from the v67 update: patch-level version bump even with breaking changes (release **1.0.5**); removed endpoints mean deleting the SDK methods outright, without deprecation.

## Where things stand

- `main` is at release 1.0.4 (PR #3, merge 6bdcdda). The repo specs (`docs/api/{cloud,admin,bots}.yaml`) are at **v67**.
- The live server (`https://app.peoplepowerco.com/cloud/apidocs/yaml/{cloud,admin,bots}.yaml`) serves **v68** for all three specs. Fetched 2026-12-21.
- The v67 update (PR #3, commit 5f5e49e) is the model for this work.
- `docs/API_SPEC_V67_PLAN.md` was never committed. Commit it with this plan, or delete it.

## What changed from v67 to v68

The diff covers operations, parameters, request bodies, responses and descriptions. No component schemas changed.

### Cloud (`/cloud/json/...`)

| Change | Endpoint | SDK impact |
|---|---|---|
| New | `GET /cloud/json/feedback` ("Get Crowd Feedback": the user's own feedback). Query: `appName`, `type` (1 feature request, 2 problem report), `startPos`, `length` (default 100), `startDate`, `endDate`. All optional. | Add `UserCommunication.get_feedback`. |
| Removed | `GET /cloud/json/feedback/{appName}/{type}` ("Get Crowd Feedback by Searching") | Delete `UserCommunication.get_feedback_by_search` (`apis/app/user_communication.py:408`). `get_feedback` replaces it. Its `product_id`, `product_category` and `disabled` filters have no equivalent. **Breaking.** |
| Removed | `PUT /cloud/json/feedback/{feedbackId}/{rank}` ("Vote for Feedback") | Delete `UserCommunication.vote_for_feedback` (`user_communication.py:475`). **Breaking.** |
| Changed | `POST /cloud/json/feedback`: `productId` and `productCategory` dropped from the body; the public voting sentence dropped from the description | Docstring only for `post_feedback` (`user_communication.py:371`): drop the voting sentence and any mention of product fields. The method takes a dict, so its signature stays. |
| Changed | `GET /cloud/json/feedback/{feedbackId}`: response adds `creationDate` and `creationDateMs`, drops `enabled`, `productCategory`, `productId`, `rank` and `votingCount` | Docstring only for `get_specific_feedback` (`user_communication.py:452`). |
| Changed | `GET /cloud/json/escalations`: optional `locationTag` (multiple values, used with `organizationId` only) | Add `location_tag: str \| list[str] = None` to `Locations.get_escalations` (`apis/app/locations.py:824`). |
| Changed | `GET /cloud/json/eventSubscriptions`: optional `staffId` ("as called by this staff user"); response items add `subOrgs` | Add `staff_id: str = None` to `UserCommunication.get_event_subscriptions`. Mention `subOrgs` in the return docstring. |
| Changed | `POST /cloud/json/eventSubscriptions`: subscription items add `subOrgs` (boolean, with `organizationId` only, default false) | Docstring only for `subscribe_to_events`: add `subOrgs` to the list of subscription fields. |
| Changed | `GET` and `PUT /cloud/json/signatureKey`: response adds `step2`; `admin` is deprecated as an alias of `step2`. Now accepts end-user, administrator, service or staff API keys. `appName` type fixed from integer to string in the spec. | Docstrings only (`apis/app/authentication.py:320`, `:351`). Check nothing in `src/` or the CLI reads `admin` from the response (a grep on 2026-12-21 found nothing). |
| Changed | `POST /cloud/json/devices/{deviceId}/properties`: limits stated (name 250, value 10000, index 50 characters); longer values and indexes are truncated | Docstring only for the `Devices` property methods (`apis/app/devices.py:394`, `:1317`). |
| Changed | `POST /cloud/json/userProperties`: name limited to 250 characters, value to 10000 | Docstring only (`apis/app/system_and_user_properties.py:171`). |
| Changed | `PUT /cloud/json/questions`: public aggregation sentence dropped from the description | Docstring only, if the SDK method repeats that sentence (`user_communication.py:587`). |

### Admin (`/admin/json/...`)

| Change | Endpoint | SDK impact |
|---|---|---|
| New | `GET /admin/json/notificationTemplates` ("Get Notification Templates": all uploaded templates, without content). No parameters. System configuration access only. | Add `Organizations.get_notification_templates`, next to `upload_notification_template` (`apis/admin/organizations.py:336`). |
| New | `DELETE /admin/json/notificationTemplates`. Query `name`, `brand`, `lang`, all required. System configuration access only. | Add `Organizations.delete_notification_template(name, brand, lang)`. |
| Changed | `GET /admin/json/organizations`: optional `adminId` and `staffId` ("get result as called by this admin user / staff user") | Add `admin_id: str = None` and `staff_id: str = None` to `Organizations.get_organizations` (`organizations.py:27`). |

### Bots (`/analytic/...`)

| Change | Endpoint | SDK impact |
|---|---|---|
| New | `PUT /analytic/ticket` ("Add Ticket Comment"). Body: `brand`, `lang`, and `ticket` with required `ticketId` and `comment` and an optional string map `data`. Rendered by the brand's `ticket/comment.vm` template. Runs asynchronously. | Add `Analytic.add_ticket_comment(comment_data: dict)` next to the submit method (`apis/bot/analytic.py:1255`), with the same dict-in style. |
| Changed | `POST /analytic/ticket`: optional body field `address`. If set, the bot is triggered at that data stream address after the ticket is created, and the feed carries the Zendesk ticket ID in `zenDeskTicket`. | Docstring only: add `address` to the listed `ticket_data` fields. |

### Gaps from before v68, closed in this release

| Change | Endpoint | SDK impact |
|---|---|---|
| Missing since before v67 | `GET /cloud/json/location/{locationId}/subs` ("Get Sub-Locations History"). Query `startDate` (required), `endDate`, `parents`. | Added `Locations.get_sub_locations_history`. |
| Spec typo | `POST /clouse/json/openai` and `GET /clouse/json/openaiToken` | Already implemented in `apis/app/ai.py` at `/cloud/json/...`. A request with no credentials on 2026-12-21 got an API error from `/cloud/json/openai` and `/cloud/json/openaiToken`, and the web app or an nginx 405 from `/clouse/`. Docstrings and reference links updated; `tests/check_endpoint_implementation.py` now maps `/clouse/` to `/cloud/` so the report counts them. |

### `_v2` methods folded into the originals

Each pair had one method on a path or verb the spec does not have. The original name now follows the spec and the `_v2` copy is deleted (decision 2026-12-21). No Care Daily code outside python-core calls these methods (searched `~/Developer/PPC` on 2026-12-21).

| Method | Spec | Was |
|---|---|---|
| `Locations.add_sub_location` | `PUT /cloud/json/location/{locationId}/subs`, `startDate` | `POST .../subLocations` (not in the spec) |
| `Locations.delete_sub_location` | `DELETE .../subs`, `endDate` | `DELETE .../subLocations`; `_v2` had no `endDate` |
| `Devices.register_device` | `POST /cloud/json/devices`, device fields in the query string, optional `{"properties": [...]}` body, optional `ACTIVATION_KEY` header | `POST /devices/{deviceId}` (not in the spec); `_v2` sent the fields in the body |
| `Devices.set_device_properties` | `POST`, `locationId` required, body key `property` | `PUT` with `properties`, encoded twice; `_v2` had no `locationId` and used `properties` |
| `Devices.set_firmware_update_status` | `PUT /cloud/json/fwupdate`, `deviceId`, `index`, `startDate` | `PUT /devices/{deviceId}/firmware` with `jobId` (not in the spec) |

Also in this release: `Devices.get_firmware_update_jobs` (`GET /devices/{deviceId}/firmware`, not in the spec) is deleted in favor of `get_firmware_jobs`. Four `Devices` methods (`update_device`, `upload_sensitivity_map`, `register_device_voip_account`, `make_device_voip_call`) passed `json.dumps(body)` as `ep_json`; `requests` then sends a quoted string, so they now pass the dict.

Follow-up, not in this release: the same `ep_json=json.dumps(...)` bug is in 11 more places (`locations.py` 8, `device_measurements.py` 1, bot `bot_store.py` 1, `bot_developer.py` 1).

## Steps

1. **Branch.** Create `api-spec-v68` from `main`.
2. **Replace the specs** in `docs/api/` with the v68 files, then read `git diff docs/api/` once for anything the tables above miss.
3. **Make the SDK changes** in the tables. No new API classes, so the factory chain in `caredaily.py` stays as it is. Update docstring reference links to the v68 operation IDs (the new feedback endpoint's operation ID is `Get user's own Crowd Feedback by searching`, not its summary).
4. **Write tests** with the mocked-adapter pattern under `tests/caredaily/`: `get_feedback`, the new `get_escalations`, `get_event_subscriptions` and `get_organizations` parameters, both notification template methods, and `add_ticket_comment`. Each asserts the path, `ep_params` and headers. Delete the tests for `get_feedback_by_search` and `vote_for_feedback`, and update `tests/ENDPOINT_IMPLEMENTATION_REPORT.md`.
5. **Check** with `ruff check src/`, `ruff format src/`, and `pytest` on 3.10 and 3.14, in a separate venv (the shared `caredaily-agents/venv` has a broken botlab pytest plugin).
6. **Update the docs**: `docs/CARE_DAILY_APIS.md`, `.claude/skills/caredaily/SKILL.md`, `okf/apis/api-surface.md`, `okf/apis/authentication-and-signature-login.md` (the `step2` field), and a dated entry in `okf/log.md`. In the external bundle (`~/Developer/PPC/knowledge`), update `services/zendesk.md` for the ticket comment endpoint and the `address` field, then add a `log.md` entry and run `okf.py index` and `okf.py validate`.
7. **Release.** Move `pyproject.toml` and `src/caredaily/__init__.py` to 1.0.5. Add a changelog entry that says "API specs updated to server API v68", lists the two removed feedback methods as breaking, and adds the 1.0.5 compare link.

## Decisions (2026-12-21)

- **`get_feedback` is a new method.** `get_feedback_by_search` is deleted. The new endpoint returns only the signed-in user's own feedback, so it is not a drop-in replacement.
- **`staff_id` and `admin_id` go only on the methods v68 changed:** `get_event_subscriptions` and admin `get_organizations`. No sweep of other endpoints in this release.

## Reproducing the diff

The diff scripts and the fetched v68 specs are in the session scratchpad, which a reboot can clear:
`/private/tmp/claude-501/s/430261346262/scratchpad/tools/specdiff.py` (operations, parameters, bodies, responses, schemas),
`/private/tmp/claude-501/s/430261346262/scratchpad/tools/show.py` (field-level diff for named operations), and
`/private/tmp/claude-501/s/430261346262/scratchpad/apidocs68/`. Run them with:

```bash
python3 -I specdiff.py docs/api/cloud.yaml <v68>/cloud.yaml
python3 -I show.py docs/api/cloud.yaml <v68>/cloud.yaml "GET /cloud/json/feedback parameters"
```
