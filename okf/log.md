# Log

## 2026-12-21

* **Update**: Server API spec v67 → v68. No API classes added or removed. Added `UserCommunication.get_feedback`, admin `Organizations.get_notification_templates` / `delete_notification_template`, and bot `Analytic.add_ticket_comment`; new filters `location_tag` on `get_escalations`, `staff_id` on `get_event_subscriptions`, `admin_id` / `staff_id` on admin `get_organizations`. Added `Locations.get_sub_locations_history` (`GET /cloud/json/location/{locationId}/subs`, missing since before v67). Removed `UserCommunication.get_feedback_by_search` and `vote_for_feedback`. Confirmed against the server that the spec's `/clouse/json/openai` and `openaiToken` paths are a typo for `/cloud/json/`, which the `AI` class already calls. Updated the api-surface and authentication concepts (signature key `step2`).

## 2026-12-08

* **Update**: Server API spec v65 → v67. No API classes added or removed. Added event subscriptions on `UserCommunication`; staff, `add_brand` and `upload_notification_template` on admin `Organizations`; `Devices.lock_preregistered_devices`. Removed `UserCommunication.support`, `DeviceMeasurements.send_device_commands`, and bot `Analytic.set_device_parameters` / `inject_device_parameters`. Updated the api-surface concept.

## 2026-10-06
### Graph gardening

* Linked “App APIs” and “admin APIs” in [API Surface](/apis/api-surface.md) to the developer-knowledge Cloud API and Admin API concepts.
* Link changes only; no claims or trust fields changed.

## 2026-10-05

* **Update**: Server API spec v63 → v65. Removed the `Weather` (app) and `Challenges` (admin) API classes and their factory entries, user codes methods on `UserAccounts`, and bot `Analytic.get_challenge_participants`; added escalations (`get/create/update_escalation`) on `Locations`. Updated the api-surface concept.

## 2026-09-11

* **Update**: Recorded the new Claude Code project skill `.claude/skills/caredaily/SKILL.md` (SDK/CLI usage guide: factories, auth flows including TOTP/RSA signature, gotchas) in the repo-layout concept, along with the `.gitignore` change (`.claude/*` + `!.claude/skills/`) that makes skills the only tracked part of `.claude/`. Merged to main in peoplepower/python-core (commit 558a508).
* **Creation**: Scaffolded the python-core bundle from the OKF v0.2 boilerplate. Authored initial concepts: repo layout, request flow / RestAdapter, CareDaily entry-point factories, configuration system, API surface, authentication and signature login, caredaily CLI, and the mocked-adapter test pattern. Registered the bundle as `python-core` in the machine registry.
* **Finding**: The `APIKeyType` enum values in `src/caredaily/models.py` (USER=0, ADMIN=11, ACCESS_TOKEN=13, REFRESH_TOKEN=14, SERVICE=15, ANALYTIC=16) do not match the USER=1/ADMIN=2/ANALYTIC=3 summary in CLAUDE.md; concepts here record the code's actual values.
