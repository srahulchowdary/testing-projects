# API Test Cases — ReqRes

Executed 2026-12-17 against https://reqres.in: **32 passed / 16 failed / 48 total (66.7%)**. Full evidence in `results/execution-log.md`.

| ID | Endpoint | Method | Scenario | Request Data | Expected Status | Expected Response Checks | Priority | Actual Result | Status |
|---|---|---|---|---|---|---|---|---|---|
| API-001 | /api/users?page=2 | GET | List users, page 2 | Query: page=2 | 200 | page=2, per_page=6, total=12, total_pages=2, data has 6 users, first id=7 | High | HTTP 200 | PASS |
| API-002 | /api/users?page=1 | GET | List users, page 1 (pagination start) | Query: page=1 | 200 | page=1, 6 users, first id=1 | High | HTTP 200 | PASS |
| API-003 | /api/users?per_page=3 | GET | Custom page size | Query: per_page=3 | 200 | per_page=3, total_pages=4, 3 users returned | Medium | HTTP 200 | PASS |
| API-004 | /api/users?per_page=12 | GET | Page size equals total records | Query: per_page=12 | 200 | All 12 users on one page, total_pages=1 | Medium | HTTP 200 | PASS |
| API-005 | /api/users?page=99 | GET | Page beyond last page (boundary) | Query: page=99 | 200 | Empty data array, total still 12, no crash | Medium | HTTP 200 | PASS |
| API-006 | /api/users?page=abc | GET | Non-numeric page value (negative) | Query: page=abc | 400 | Validation error for invalid page parameter | Medium | HTTP 200 | FAIL |
| API-007 | /api/users?page=0 | GET | Page zero (boundary) | Query: page=0 | 400 | Validation error; pages are 1-based | Low | HTTP 200 | FAIL |
| API-008 | /api/users?page=-1 | GET | Negative page value (negative) | Query: page=-1 | 400 | Validation error for negative page | Low | HTTP 200 | FAIL |
| API-009 | /api/users | GET | List users, no query params (defaults) | No params | 200 | Defaults to page=1, per_page=6 | High | HTTP 200 | PASS |
| API-010 | /api/users/2 | GET | Get single user by valid ID | Path id=2 | 200 | data.id=2, email janet.weaver@reqres.in, first/last name and avatar present | High | HTTP 200 | PASS |
| API-011 | /api/users/1 | GET | Schema & data-type validation of user object | Path id=1 | 200 | id is int, email matches email pattern, names are strings, avatar is a URL | High | HTTP 200 | PASS |
| API-012 | /api/users/2 | GET | Response headers on success | Path id=2 | 200 | Content-Type is application/json, CORS allows any origin | Medium | HTTP 200 | PASS |
| API-013 | /api/users/23 | GET | Non-existent user ID (negative) | Path id=23 | 404 | 404 with empty/error body, no user data | High | HTTP 404 | PASS |
| API-014 | /api/users/0 | GET | User ID zero (boundary) | Path id=0 | 404 | 404, no user data | Medium | HTTP 404 | PASS |
| API-015 | /api/users/-1 | GET | Negative user ID (negative) | Path id=-1 | 404 | 404, no user data | Medium | HTTP 404 | PASS |
| API-016 | /api/users/abc | GET | Non-numeric user ID (negative) | Path id=abc | 404 | 404 (or 400), no user data, no 500 crash | Medium | HTTP 404 | PASS |
| API-017 | /api/unknown | GET | List resource (colours) collection | No params | 200 | Paginated list, first item cerulean 2000 | Low | HTTP 200 | PASS |
| API-018 | /api/unknown/2 | GET | Get single resource by ID | Path id=2 | 200 | fuchsia rose, colour #C74375, pantone 17-2031 | Low | HTTP 200 | PASS |
| API-019 | /api/unknown/23 | GET | Non-existent resource ID (negative) | Path id=23 | 404 | 404, no data | Medium | HTTP 404 | PASS |
| API-020 | /api/users?delay=2 | GET | Delayed response handling | Query: delay=2 | 200 | Responds 200 after ~2s delay, still within 8s timeout | Low | HTTP 200 | PASS |
| API-021 | /api/users | POST | Create user with valid data | {"name": "Rahul Sureddi", "job": "QA Engineer"} | 201 | 201, echoes name/job, server id and createdAt timestamp present | High | HTTP 201 | PASS |
| API-022 | /api/users | POST | Create user with empty body (negative) | {} | 400 | Validation error: name/job are required | High | HTTP 201 | FAIL |
| API-023 | /api/users | POST | Create user with blank strings (negative) | {"name": "", "job": ""} | 400 | Validation error for blank fields | Medium | HTTP 201 | FAIL |
| API-024 | /api/users | POST | Create user missing job field (negative) | {"name": "Rahul"} | 400 | Validation error: job is required | Medium | HTTP 201 | FAIL |
| API-025 | /api/users | POST | Create user with wrong data types (negative) | {"name": 123, "job": true} | 400 | Validation error: name/job must be strings | Medium | HTTP 201 | FAIL |
| API-026 | /api/users | POST | Create user with very long name (boundary) | {"name": "<500 chars>", "job": "QA"} | 400 | Validation error or documented length limit enforced | Low | HTTP 201 | FAIL |
| API-027 | /api/users | POST | Malformed JSON body (negative) | {invalid json | 400 | 400 with invalid_json style error, no 500 | High | HTTP 400 | PASS |
| API-028 | /api/users | POST | Wrong Content-Type (negative) | name=Rahul&job=QA as text/plain | 415 | 415 Unsupported Media Type (or 400) | Medium | HTTP 201 | FAIL |
| API-029 | /api/users/2 | PUT | Full update of existing user | {"name": "Rahul Sureddi", "job": "Senior QA Engineer"} | 200 | 200, echoes updated fields, updatedAt present | High | HTTP 200 | PASS |
| API-030 | /api/users/2 | PATCH | Partial update of existing user | {"job": "Automation Tester"} | 200 | 200, job updated, updatedAt present | High | HTTP 200 | PASS |
| API-031 | /api/users/999 | PUT | Update non-existent user (negative) | {"name": "Ghost", "job": "Nobody"} | 404 | 404: cannot update a user that does not exist | High | HTTP 200 | FAIL |
| API-032 | /api/users/999 | PATCH | Partial-update non-existent user (negative) | {"job": "Nobody"} | 404 | 404 for unknown ID | Medium | HTTP 200 | FAIL |
| API-033 | /api/users/2 | DELETE | Delete existing user | Path id=2 | 204 | 204 No Content, empty body | High | HTTP 204 | PASS |
| API-034 | /api/users/999 | DELETE | Delete non-existent user (negative) | Path id=999 | 404 | 404 (or documented idempotent 204) | Medium | HTTP 204 | FAIL |
| API-035 | /api/users/2 | POST | Unsupported method on user resource (negative) | {"name": "x"} | 405 | 405 Method Not Allowed | Medium | HTTP 201 | FAIL |
| API-036 | /api/register | POST | Register with valid defined user | {"email": "eve.holt@reqres.in", "password": "pistol"} | 200 | 200 with numeric id and auth token | High | HTTP 200 | PASS |
| API-037 | /api/register | POST | Register without password (negative) | {"email": "eve.holt@reqres.in"} | 400 | 400 error: Missing password | High | HTTP 400 | PASS |
| API-038 | /api/register | POST | Register with undefined email (negative) | {"email": "unknown@example.com", "password": "pistol"} | 400 | 400 error explaining only defined users can register | Medium | HTTP 400 | PASS |
| API-039 | /api/login | POST | Login with valid credentials | {"email": "eve.holt@reqres.in", "password": "cityslicka"} | 200 | 200 with auth token | High | HTTP 200 | PASS |
| API-040 | /api/login | POST | Login without password (negative) | {"email": "eve.holt@reqres.in"} | 400 | 400 error: Missing password | High | HTTP 400 | PASS |
| API-041 | /api/login | POST | Login with wrong password (auth negative) | {"email": "eve.holt@reqres.in", "password": "wrong-password"} | 401 | 401 Unauthorized, no token issued | High | HTTP 200 | FAIL |
| API-042 | /api/login | POST | Login with unknown email (auth negative) | {"email": "nobody@example.com", "password": "x"} | 400 | 400/401 error, no token issued | High | HTTP 400 | PASS |
| API-043 | /api/login | POST | Login with malformed email (negative) | {"email": "not-an-email", "password": "x"} | 400 | 400 validation error, no token | Medium | HTTP 400 | PASS |
| API-044 | /api/users/2 | GET | Invalid bearer token handling (auth) | Header: Authorization: Bearer invalid-token | 401 | 401 for invalid credentials (API must not silently accept them) | Medium | HTTP 401 | PASS |
| API-045 | /api/nonexistent-endpoint | GET | Unknown endpoint (negative) | Path /api/nonexistent-endpoint | 404 | 404 Not Found for undefined route | Medium | HTTP 401 | FAIL |
| API-046 | /api/users | OPTIONS | CORS preflight request | Origin + Access-Control-Request-Method: GET | 204 | 204/200 with Access-Control-Allow-Origin header | Low | HTTP 204 | PASS |
| API-047 | /api/users/2 | GET | Persistence check after DELETE (state) | GET user 2 after API-033 deleted it | 404 | Deleted user stays deleted (real APIs persist state) | Medium | HTTP 200 | FAIL |
| API-048 | /api/users/2 | GET | Response time sanity (performance smoke) | Path id=2 | 200 | Responds within 3000 ms | Low | HTTP 200 | PASS |
