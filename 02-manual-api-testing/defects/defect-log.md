# Defect & Observation Log — ReqRes API

All items below were reproduced live during execution (see
`results/execution-log.json` for timestamps, status codes and response
previews). **Important context:** ReqRes is a free *practice/fake* API, so
several items are known design limitations rather than product bugs. Each
report states which it is — in a real product, every one of these would be
raised as a defect.

Severity scale: Critical / High / Medium / Low.

---

## BUG-001 — Login succeeds with a wrong password

- **Severity:** High · **Priority:** High · **Type:** Real defect behaviour (practice-API limitation)
- **Endpoint:** `POST /api/login` · **Test case:** API-041
- **Steps:** Send `{"email": "eve.holt@reqres.in", "password": "wrong-password"}`.
- **Expected:** `401 Unauthorized`, error body, no token.
- **Actual:** `200 OK` with a valid-looking token `QpwL5tke4Pnpja7X4`.
- **Impact:** Authentication is not actually verified; anyone who knows an
  email address can "log in". In production this is a critical security flaw.

## BUG-002 — Create user accepts empty / blank / incomplete / mistyped data

- **Severity:** Medium · **Priority:** High · **Type:** Practice-API limitation (no validation)
- **Endpoint:** `POST /api/users` · **Test cases:** API-022, 023, 024, 025, 026
- **Steps:** POST `{}`, then `{"name": "", "job": ""}`, then `{"name": "Rahul"}`
  (no job), then `{"name": 123, "job": true}`, then a 500-character name.
- **Expected:** `400 Bad Request` with field-level validation errors.
- **Actual:** `201 Created` in every case, with a generated `id` and
  `createdAt`. No required-field, blank-value, data-type or length validation.
- **Impact:** Invalid records enter the system silently; downstream consumers
  cannot trust the data.

## BUG-003 — Update/delete of non-existent user reports success

- **Severity:** Medium · **Priority:** Medium · **Type:** Practice-API limitation (simulated writes)
- **Endpoints:** `PUT/PATCH/DELETE /api/users/999` · **Test cases:** API-031, 032, 034
- **Steps:** PUT, PATCH and DELETE user ID 999 (does not exist; only 12 users).
- **Expected:** `404 Not Found`.
- **Actual:** PUT/PATCH return `200` with `updatedAt`; DELETE returns `204`.
- **Impact:** Clients cannot distinguish real updates from no-ops; sync and
  audit logic built on these responses would be wrong.

## BUG-004 — Writes are not persisted (deleted user still retrievable)

- **Severity:** Medium · **Priority:** Medium · **Type:** Practice-API limitation (by design)
- **Endpoint:** `DELETE /api/users/2` then `GET /api/users/2` · **Test case:** API-047
- **Steps:** DELETE user 2 (returns 204), then GET user 2.
- **Expected:** `404 Not Found` after deletion.
- **Actual:** `200 OK` with the full user record — nothing was deleted.
- **Impact:** State-based test flows (create → read → update → delete) cannot
  be verified end-to-end against this API.

## BUG-005 — Invalid pagination parameters are silently ignored

- **Severity:** Low · **Priority:** Medium · **Type:** Practice-API limitation
- **Endpoint:** `GET /api/users` · **Test cases:** API-006, 007, 008
- **Steps:** Request `?page=abc`, `?page=0` and `?page=-1`.
- **Expected:** `400 Bad Request` for invalid page values.
- **Actual:** `200 OK` in all cases — `page=abc` and `page=0` quietly return
  page 1; `page=-1` returns page −1 in the metadata with page-1 data.
- **Impact:** Client bugs are masked; inconsistent metadata (`page: -1`)
  can break pagination UI logic.

## BUG-006 — Wrong Content-Type accepted on create

- **Severity:** Low · **Priority:** Medium · **Type:** Practice-API limitation
- **Endpoint:** `POST /api/users` · **Test case:** API-028
- **Steps:** POST `name=Rahul&job=QA` with `Content-Type: text/plain`.
- **Expected:** `415 Unsupported Media Type` (or 400).
- **Actual:** `201 Created`; body ignored, empty user created.
- **Impact:** Misconfigured clients appear to work while their data is lost.

## BUG-007 — Unsupported method on user resource creates a user

- **Severity:** Medium · **Priority:** Medium · **Type:** Practice-API limitation
- **Endpoint:** `POST /api/users/2` · **Test case:** API-035
- **Steps:** POST to an existing user URL.
- **Expected:** `405 Method Not Allowed`.
- **Actual:** `201 Created` — treated as a create.
- **Impact:** REST contract violation; accidental POSTs create stray records.

## BUG-008 — Unknown endpoint returns 401 instead of 404

- **Severity:** Low · **Priority:** Low · **Type:** Observation
- **Endpoint:** `GET /api/nonexistent-endpoint` · **Test case:** API-045
- **Expected:** `404 Not Found`.
- **Actual:** `401` with `missing_api_key` error — the API's newer key-based
  routing answers before route matching.
- **Impact:** Misleading status code makes client debugging harder; 401
  suggests an auth problem where the real problem is a wrong URL.

## OBS-001 — Aggressive rate limiting drops connections

- **Severity:** Low · **Type:** Observation / environment note
- **Detail:** `RateLimit-Limit: 20` per 60 s. Exceeding it caused dropped
  connections (`RemoteDisconnected` / `IncompleteRead`) rather than a clean
  `429 Too Many Requests` in several early runs. The test runner throttles
  to one request per 4.5 s and retries transport errors; three cases
  (API-011, 025, 035) needed a merged re-run to get clean results.
- **Recommendation:** Return `429` with `Retry-After` instead of dropping
  the connection.

## OBS-002 — Static, non-JWT auth token

- **Severity:** Low · **Type:** Practice-API limitation
- **Detail:** Login/register always return the same token
  (`QpwL5tke4Pnpja7X4`) for every defined user; it is not a signed JWT and
  carries no expiry. Fine for practice, unusable for real auth testing
  beyond request/response shape.
