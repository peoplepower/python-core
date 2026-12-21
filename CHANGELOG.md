All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Changed
- SystemAndUserProperties: `set_user_properties` now sends `POST`, the only
  verb the server maps for `/cloud/json/userProperties` (it sent `PUT`). A list
  of property objects is now wrapped as `{"property": [...]}`, which is what the
  server reads; it was sent as a bare list (breaking for callers who relied on
  passing the wrapped body themselves)

### Removed
- SystemAndUserProperties: `post_user_properties`, a duplicate of
  `set_user_properties` that linked to an operation the spec does not have
  (breaking)

### Fixed
- Request bodies that were JSON-encoded twice, so the server received a quoted
  string instead of an object: Locations `create_location`, `update_location`,
  `post_location_event`, `add_location_users`, `put_narrative`, `put_state`,
  `put_time_state`, and `add_location_presence`; DeviceMeasurements
  `send_device_command`; BotStore `send_data_stream_message`; BotDeveloper
  `set_message_topics`. A new test fails if any API method passes
  `json.dumps(...)` as `ep_json`

## [1.0.5] - 2026-12-21

### Added
- UserCommunication: `get_feedback` for the new `GET /cloud/json/feedback`,
  which returns the signed in user's own crowd feedback
- UserCommunication: `staff_id` on `get_event_subscriptions`
- Locations: `location_tag` filter on `get_escalations`, used with
  `organization_id`
- Admin Organizations: `get_notification_templates` and
  `delete_notification_template` (`GET` and `DELETE
  /admin/json/notificationTemplates`)
- Admin Organizations: `admin_id` and `staff_id` on `get_organizations`
- Bot Analytic: `add_ticket_comment` (`PUT /analytic/ticket`) adds a comment to
  an existing Zendesk ticket
- Locations: `get_sub_locations_history`
  (`GET /cloud/json/location/{locationId}/subs`), the history of parent or
  child location associations

### Changed
- API specs (cloud, admin, bots) updated to server API v68
- Docstrings updated for v68: `subOrgs` on event subscriptions, the `step2`
  field on signature key responses (`admin` is now a deprecated alias),
  property length limits, the feedback response fields, and the `address`
  field on `submit_ticket`
- AI: docstrings for `send_openai_request` and `get_openai_token` list the
  `openai_path` values and the `expiry` unit, and record that the spec's
  `/clouse/json/` paths are a typo: the server serves `/cloud/json/openai` and
  `/cloud/json/openaiToken`, which the SDK already calls
- Locations: `add_sub_location` and `delete_sub_location` now call
  `PUT` / `DELETE /cloud/json/location/{locationId}/subs`; the old
  `/subLocations` path is no longer in the spec. `add_sub_location` takes
  `start_date` and `delete_sub_location` takes `end_date`
- Devices: `register_device` now calls `POST /cloud/json/devices` with the device
  ID in the query string, and adds `proxy_id`, `auth_token`, `properties` (sent
  as the request body) and `activation_key` (sent as the `ACTIVATION_KEY`
  header). `start_date_ms` is renamed `start_date` and accepts milliseconds or
  ISO 8601; `new_device` is removed, since the spec has no such parameter
  (breaking)
- Devices: `set_device_properties` now uses `POST` with the body key `property`,
  as the spec defines; it used `PUT`, the key `properties`, and a body encoded
  as JSON twice (breaking)
- Devices: `set_firmware_update_status` now calls `PUT /cloud/json/fwupdate` with
  `device_id` in the query string, and takes `index` and `start_date`; `job_id`
  is removed, since the spec has no such parameter (breaking)

### Fixed
- Devices: `update_device` (spaces), `upload_sensitivity_map`,
  `register_device_voip_account`, and `make_device_voip_call` sent their JSON
  body encoded twice, so the server received a quoted string instead of an
  object

### Removed
- UserCommunication: `get_feedback_by_search`
  (`GET /cloud/json/feedback/{appName}/{type}`); use `get_feedback`, which
  returns only the signed in user's feedback (breaking)
- UserCommunication: `vote_for_feedback`
  (`PUT /cloud/json/feedback/{feedbackId}/{rank}`) (breaking)
- Locations: `add_sub_location_v2` and `delete_sub_location_v2`; use
  `add_sub_location` and `delete_sub_location` (breaking)
- Devices: `register_device_v2`, `set_device_properties_v2`, and
  `set_firmware_update_status_v2`; use the methods without `_v2` (breaking)
- Devices: `get_firmware_update_jobs` (`GET /cloud/json/devices/{deviceId}/firmware`,
  not in the spec); use `get_firmware_jobs` (breaking)

## [1.0.4] - 2026-12-08

### Added
- UserCommunication: `subscribe_to_events`, `get_event_subscriptions`, and
  `delete_event_subscriptions` for the new `/cloud/json/eventSubscriptions`
  endpoints
- UserCommunication: `escalation_id` filter on `get_notifications`;
  `subscription_type` on `post_push_notification_token`
- Admin Organizations: `get_staff`, `add_staff`, and `remove_staff` for the new
  `/admin/json/organizations/{organizationId}/staff` endpoints
- Admin Organizations: `add_brand` (`POST /admin/json/brands`) and
  `upload_notification_template` (`POST /admin/json/notificationTemplates`)
- Devices: `lock_preregistered_devices` (`PUT /cloud/json/preregistered`)
- DeviceMeasurements: `organization_id` on `submit_data_request`

### Changed
- API specs (cloud, admin, bots) updated to server API v67
- Devices: `get_firmware_jobs` and `set_firmware_update_status_v2` now require
  `location_id`; `user_id` is removed (breaking)
- Devices: `get_preregistered_device` calls `GET /cloud/json/preregistered` and
  accepts a list of device IDs; the response lists them under `devices`
  instead of a single `device` (breaking)
- Bot Analytic: `upload_goicon_document` parameter `visible_to_residents`
  renamed to `visible_to_resident` (breaking)

### Removed
- UserCommunication: `support` (`POST /cloud/json/support`)
- DeviceMeasurements: `send_device_commands` (`PUT /cloud/json/parameters`);
  use `send_device_command` for one device at a time
- Bot Analytic: `set_device_parameters` and `inject_device_parameters`
  (`POST /analytic/devices/{deviceId}/parameters`)
- Admin Locations: `delete` on `add_update_delete_organization_locations`;
  use `delete_organization_location` instead

## [1.0.3] - 2026-10-05

### Added
- Locations: `get_escalations`, `create_escalation`, and `update_escalation`
  for the new `/cloud/json/escalations` endpoints
- Locations: `escalation_id` filter on `get_narratives`; narratives can carry an
  `escalationId` in `put_narrative`

### Changed
- API specs (cloud, admin, bots) updated to server API v65
- DeviceTypesAndParameters: `add_default_rule` now requires `location_id`
  (breaking)

### Removed
- Weather API class (all `/cloud/json/weather/...` endpoints removed from the spec)
- Admin Challenges API class (`/admin/json/organizations/{organizationId}/challenges...`)
- Bot Analytic: `get_challenge_participants` (`/analytic/admin/challenges/{challengeId}/participants`)
- UserAccounts: `put_user_code`, `get_user_codes`, `delete_user_code` (`/cloud/json/userCodes`)
- DeviceTypesAndParameters: `simple` and `organization_id` on `get_device_types`
- PaidServices: `get_card` on `get_location_service_plans`

## [1.0.2] - 2026-09-11

### Added
- Admin Users: `get_notification_assignments` and `update_notification_assignments`
  for the new `/admin/json/organizations/{organizationId}/notificationAssignments`
  endpoints (replace the removed bot store botNotifications endpoints)
- Locations: `store` parameter on `put_narrative` (publish-only narratives)
- Admin Reports: `sub_orgs` and `demand_user_id` filters on `get_report_executions`

### Changed
- API specs (cloud, admin, bots) updated to server API v63
- Bot Analytic: `send_ai_request` rewritten for the new AI agents contract —
  takes `message`, `conversation_id`, `request_id`, `location_id`, `timeout_ms`
  instead of `model_name`/`ai_data`/`key` (breaking)

### Removed
- Bot BotStore: `get_bot_notifications` and `update_bot_notifications`
  (`/cloud/appstore/botNotifications/{organizationId}` removed from the v63 spec;
  use the admin notificationAssignments APIs instead)

## [1.0.0] - 2026-01-11

### Added
- Initial release of CareDaily Python SDK
- Comprehensive API client for CareDaily cloud platform
- CLI tool (`caredaily`) for device and account management
- Support for App APIs: Authentication, UserAccounts, Locations, Devices, DeviceMeasurements, and more
- Support for Admin APIs: System, Organizations, Users, Groups, Billing, and more
- Support for Bot APIs: BotDeveloper, DeveloperTeams, BotStore
- Support for Service APIs: AI, Questions, Tags, Variables, VoiceCalls
- Support for Device APIs: Execution
- Profile-based configuration system with `~/.caredaily/config` and `~/.caredaily/credentials`
- RestAdapter HTTP client with standardized error handling
- Pydantic models for type-safe API responses
- Full test suite with 86 tests and pytest-cov integration
- Comprehensive README with installation and usage examples
- CLI commands: `configure`, `ping`, `login`, `cloud-connectivity`
- Support for multiple API key types (User, Admin, Analytic)
- SSL verification and proxy support
- Modern src-layout package structure
- Apache 2.0 license

### Documentation
- Complete API reference documentation links
- Detailed CLAUDE.md for development guidance
- Contributing guidelines (CONTRIBUTING.md)
- Code of Conduct (CODE_OF_CONDUCT.md)
- Installation and quick start guide
- SDK and CLI usage examples

[Unreleased]: https://github.com/peoplepower/python-core/compare/v1.0.5...HEAD
[1.0.5]: https://github.com/peoplepower/python-core/compare/v1.0.4...v1.0.5
[1.0.4]: https://github.com/peoplepower/python-core/compare/v1.0.3...v1.0.4
[1.0.3]: https://github.com/peoplepower/python-core/compare/v1.0.2...v1.0.3
[1.0.2]: https://github.com/peoplepower/python-core/compare/v1.0.0...v1.0.2
[1.0.0]: https://github.com/peoplepower/python-core/releases/tag/v1.0.0