# Plan: update python-core to server API v67

Status: implemented on branch `api-spec-v67` on 2026-12-08, not committed yet.
Decisions: release 1.0.4; removed methods are deleted outright; event subscriptions go on `UserCommunication`; staff, `add_brand` and `upload_notification_template` go on admin `Organizations`.

## Where things stand

- The repo specs (`docs/api/{cloud,admin,bots}.yaml`) are at **v65**, from release 1.0.3 (commit 268ae2c, PR #1).
- The live server (`https://app.peoplepowerco.com/cloud/apidocs/yaml/{cloud,admin,bots}.yaml`) serves **v67** for all three specs. Fetched 2026-12-08.
- The v65 update (PR #1) is the model for this work: replace the specs, change the SDK, write tests, then update the docs, the skill, the OKF bundle and the version.

## What changed from v65 to v67

The body review in step 2 found two more changes: the admin location move dropped its `delete` body field, and `organizationId` on `POST /cloud/json/dataRequests` moved from each request item to the query string. `GET /cloud/json/preregistered` now returns a `devices` list instead of a single `device`.

### Cloud (`/cloud/json/...`)

| Change | Endpoint | SDK impact |
|---|---|---|
| New | `GET/POST/DELETE /cloud/json/eventSubscriptions` | Add `get_event_subscriptions`, `subscribe_to_events` and `delete_event_subscriptions`. Their home is undecided (`UserCommunication` is the likely fit; see open questions). |
| New | `GET /cloud/json/preregistered` (query `deviceId`, required) | Replaces `GET /cloud/json/preregistered/{deviceId}`. `Devices.get_preregistered_device` (`apis/app/devices.py:800`) moves from a path parameter to a query parameter. The signature stays the same. |
| New | `PUT /cloud/json/preregistered` ("Lock pre-registered devices to proxy") | Add a new method on `Devices`. |
| Removed | `GET /cloud/json/preregistered/{deviceId}` | Covered by the row above. |
| Removed | `POST /cloud/json/support` | Remove the support method in `UserCommunication` (`apis/app/user_communication.py:430`). |
| Removed | `PUT /cloud/json/parameters` ("Send Commands") | Remove `DeviceMeasurements.send_device_commands` (`apis/app/device_measurements.py:152`). The per-device "Send a Command" endpoint is still in the spec. Point users to it in the changelog. |
| Changed | `GET/PUT /cloud/json/fwupdate`: `locationId` added and **required**, `userId` removed | Update the two `Devices` methods (`devices.py:627`, `:670`). **Breaking.** |
| Changed | `GET /cloud/json/notifications`: `escalationId` added | Add an optional `escalation_id` (`user_communication.py:184`). |
| Changed | `POST /cloud/json/dataRequests`: `organizationId` added | Add an optional `organization_id` (`device_measurements.py:400`). |
| Changed | `PUT /cloud/json/notificationToken/{appName}/{token}`: `subscriptionType` added | Add an optional `subscription_type` (`user_communication.py:122`). |

### Admin (`/admin/json/...`)

| Change | Endpoint | SDK impact |
|---|---|---|
| New | `GET/PUT/DELETE /admin/json/organizations/{organizationId}/staff` | Add `get_staff`, `add_staff` and `remove_staff`. They probably belong on admin `Organizations` or `Users`. |
| New | `POST /admin/json/brands` | Add `add_brand` to admin `Organizations`, next to `get_brands`. |
| New | `POST /admin/json/notificationTemplates` | Add an upload method. The class is undecided, probably admin `System` or `Organizations`. |

### Bots (`/analytic/...`)

| Change | Endpoint | SDK impact |
|---|---|---|
| Removed | `POST /analytic/devices/{deviceId}/parameters` ("Inject Device Parameters") | Remove `Analytic.inject_device_parameters`. `Analytic.set_device_parameters` (`apis/bot/analytic.py:964`) also POSTs to this path, so it has to go too, unless the body check in step 2 finds a replacement. `GET` on the same path stays. |
| Changed | `POST /analytic/goicon/documents`: `visibleToResidents` renamed to `visibleToResident` | Rename the query key (`analytic.py:1219`). Consider renaming the Python parameter as well. **Breaking** if the parameter is renamed. |

## Steps

1. **Branch.** Create `api-spec-v67` from `main`.
2. **Replace the specs** in `docs/api/` with the v67 files. Then review `git diff docs/api/` for changes the path diff cannot see: request and response schemas, enums, and description notes about permissions or deprecations. Add anything you find to the tables above.
3. **Make the SDK changes** listed in the tables. For each new API class or method, follow the three steps in CLAUDE.md (subpackage, `apis/__init__.py` export, factory chain in `caredaily.py`). Do the same for each removal. Update docstring reference links to the v67 operation IDs.
4. **Write tests** with the mocked-adapter pattern under `tests/caredaily/`. Each test asserts the path, `ep_params` and headers. Delete the tests for removed methods.
5. **Check** with `ruff check src/`, `ruff format src/`, and `pytest` on 3.10 and 3.14. CI runs 3.10 through 3.14.
6. **Update the docs**: `docs/CARE_DAILY_APIS.md`, `.claude/skills/caredaily/SKILL.md`, `okf/apis/api-surface.md`, and a dated entry in `okf/log.md`. Then update the external knowledge bundle as CLAUDE.md describes.
7. **Release.** Move `pyproject.toml` and `src/caredaily/__init__.py` to the new version. Add a changelog entry that says "API specs updated to server API v67" and lists the breaking changes. Also fix the stale compare links at the bottom of CHANGELOG.md, which are missing 1.0.3.

## Open questions

- **Version number.** This release has breaking changes: `fwupdate` now requires `locationId`, and several methods are removed. Earlier breaking spec updates only bumped the patch version (1.0.2 → 1.0.3). Do we keep that (1.0.4) or move to 1.1.0?
- **Removed methods.** Delete them outright, as PR #1 did, or keep them for one release with a `DeprecationWarning`?
- **Where new endpoints go.** Event subscriptions could go in `UserCommunication` or a new class. Staff could go in admin `Organizations` or `Users`.
- **v66.** The server jumped from v65 to v67, and nobody here has seen v66. Whatever v66 changed is already part of v67, so no separate step is needed.

## Reproducing the diff

The diff script and the fetched v67 specs are in the session scratchpad:
`/private/tmp/claude-501/s/876585605772/scratchpad/tools/specdiff.py` and
`/private/tmp/claude-501/s/876585605772/scratchpad/apidocs/`. Run it with:

```bash
python3 -I specdiff.py docs/api/cloud.yaml <v67>/cloud.yaml
```
