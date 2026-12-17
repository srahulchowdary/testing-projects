# API Test Execution Log

- **API under test:** https://reqres.in
- **Executed:** 2026-12-17T03:57:51.000236+00:00 to 2026-12-17T04:06:29.918817+00:00 (UTC)
- **Runner:** `scripts/run_api_tests.py` (Python stdlib `urllib`)
- **Result:** 32 passed / 16 failed / 48 total (66.7% pass rate)

| ID | Method | Endpoint | Expected | Actual | Time (ms) | Result |
|---|---|---|---|---|---|---|
| API-001 | GET | `/api/users?page=2` | 200 | 200 | 449.3 | PASS |
| API-002 | GET | `/api/users?page=1` | 200 | 200 | 453.2 | PASS |
| API-003 | GET | `/api/users?per_page=3` | 200 | 200 | 496.1 | PASS |
| API-004 | GET | `/api/users?per_page=12` | 200 | 200 | 441.3 | PASS |
| API-005 | GET | `/api/users?page=99` | 200 | 200 | 492.3 | PASS |
| API-006 | GET | `/api/users?page=abc` | 400 | 200 | 510.3 | FAIL |
| API-007 | GET | `/api/users?page=0` | 400 | 200 | 478.3 | FAIL |
| API-008 | GET | `/api/users?page=-1` | 400 | 200 | 468.3 | FAIL |
| API-009 | GET | `/api/users` | 200 | 200 | 525.0 | PASS |
| API-010 | GET | `/api/users/2` | 200 | 200 | 415.9 | PASS |
| API-011 | GET | `/api/users/1` | 200 | 200 | 528.8 | PASS |
| API-012 | GET | `/api/users/2` | 200 | 200 | 494.0 | PASS |
| API-013 | GET | `/api/users/23` | 404 | 404 | 493.0 | PASS |
| API-014 | GET | `/api/users/0` | 404 | 404 | 528.8 | PASS |
| API-015 | GET | `/api/users/-1` | 404 | 404 | 450.1 | PASS |
| API-016 | GET | `/api/users/abc` | 404 | 404 | 616.3 | PASS |
| API-017 | GET | `/api/unknown` | 200 | 200 | 465.9 | PASS |
| API-018 | GET | `/api/unknown/2` | 200 | 200 | 444.5 | PASS |
| API-019 | GET | `/api/unknown/23` | 404 | 404 | 524.0 | PASS |
| API-020 | GET | `/api/users?delay=2` | 200 | 200 | 2449.6 | PASS |
| API-021 | POST | `/api/users` | 201 | 201 | 550.1 | PASS |
| API-022 | POST | `/api/users` | 400 | 201 | 513.7 | FAIL |
| API-023 | POST | `/api/users` | 400 | 201 | 454.6 | FAIL |
| API-024 | POST | `/api/users` | 400 | 201 | 435.3 | FAIL |
| API-025 | POST | `/api/users` | 400 | 201 | 464.4 | FAIL |
| API-026 | POST | `/api/users` | 400 | 201 | 421.7 | FAIL |
| API-027 | POST | `/api/users` | 400 | 400 | 444.2 | PASS |
| API-028 | POST | `/api/users` | 415 | 201 | 599.1 | FAIL |
| API-029 | PUT | `/api/users/2` | 200 | 200 | 422.4 | PASS |
| API-030 | PATCH | `/api/users/2` | 200 | 200 | 620.3 | PASS |
| API-031 | PUT | `/api/users/999` | 404 | 200 | 543.4 | FAIL |
| API-032 | PATCH | `/api/users/999` | 404 | 200 | 533.3 | FAIL |
| API-033 | DELETE | `/api/users/2` | 204 | 204 | 448.5 | PASS |
| API-034 | DELETE | `/api/users/999` | 404 | 204 | 608.6 | FAIL |
| API-035 | POST | `/api/users/2` | 405 | 201 | 460.8 | FAIL |
| API-036 | POST | `/api/register` | 200 | 200 | 517.8 | PASS |
| API-037 | POST | `/api/register` | 400 | 400 | 523.2 | PASS |
| API-038 | POST | `/api/register` | 400 | 400 | 526.0 | PASS |
| API-039 | POST | `/api/login` | 200 | 200 | 520.8 | PASS |
| API-040 | POST | `/api/login` | 400 | 400 | 447.8 | PASS |
| API-041 | POST | `/api/login` | 401 | 200 | 326.6 | FAIL |
| API-042 | POST | `/api/login` | 400 | 400 | 492.0 | PASS |
| API-043 | POST | `/api/login` | 400 | 400 | 491.2 | PASS |
| API-044 | GET | `/api/users/2` | 401 | 401 | 378.5 | PASS |
| API-045 | GET | `/api/nonexistent-endpoint` | 404 | 401 | 430.7 | FAIL |
| API-046 | OPTIONS | `/api/users` | 204 | 204 | 513.7 | PASS |
| API-047 | GET | `/api/users/2` | 404 | 200 | 432.4 | FAIL |
| API-048 | GET | `/api/users/2` | 200 | 200 | 497.0 | PASS |

## Failed checks detail

### API-006 — Non-numeric page value (negative)
- ❌ actual status 200
- ❌ error check failed: 'error'
- Response preview: `{"page":1,"per_page":6,"total":12,"total_pages":2,"data":[{"id":1,"email":"george.bluth@reqres.in","first_name":"George","last_name":"Bluth","avatar":"https://reqres.in/img/faces/1-image.jpg"},{"id":2`

### API-007 — Page zero (boundary)
- ❌ actual status 200
- ❌ error check failed: 'error'
- Response preview: `{"page":1,"per_page":6,"total":12,"total_pages":2,"data":[{"id":1,"email":"george.bluth@reqres.in","first_name":"George","last_name":"Bluth","avatar":"https://reqres.in/img/faces/1-image.jpg"},{"id":2`

### API-008 — Negative page value (negative)
- ❌ actual status 200
- ❌ error check failed: 'error'
- Response preview: `{"page":-1,"per_page":6,"total":12,"total_pages":2,"data":[{"id":1,"email":"george.bluth@reqres.in","first_name":"George","last_name":"Bluth","avatar":"https://reqres.in/img/faces/1-image.jpg"},{"id":`

### API-022 — Create user with empty body (negative)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"id":"496","createdAt":"2026-12-17T04:01:39.298Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to your app with Clerk. P`

### API-023 — Create user with blank strings (negative)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"name":"","job":"","id":"636","createdAt":"2026-12-17T04:01:50.710Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to you`

### API-024 — Create user missing job field (negative)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"name":"Rahul","id":"689","createdAt":"2026-12-17T04:02:02.248Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to your ap`

### API-025 — Create user with wrong data types (negative)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"name":123,"job":true,"id":"431","createdAt":"2026-12-17T04:06:06.893Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to `

### API-026 — Create user with very long name (boundary)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"name":"RRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRRR`

### API-028 — Wrong Content-Type (negative)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"id":"142","createdAt":"2026-12-17T04:02:59.187Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to your app with Clerk. P`

### API-031 — Update non-existent user (negative)
- ❌ actual status 200
- Response preview: `{"name":"Ghost","job":"Nobody","updatedAt":"2026-12-17T04:03:14.289Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to you`

### API-032 — Partial-update non-existent user (negative)
- ❌ actual status 200
- Response preview: `{"job":"Nobody","updatedAt":"2026-12-17T04:03:19.321Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to your app with Cler`

### API-034 — Delete non-existent user (negative)
- ❌ actual status 204
- Response preview: ``

### API-035 — Unsupported method on user resource (negative)
- ❌ actual status 201
- ❌ error check failed: 'error'
- Response preview: `{"name":"x","id":"953","createdAt":"2026-12-17T04:06:30.765Z","support":{"url":"https://reqres.in/go/clerk?v=api","text":"Your AI coding agent can add authentication and user management to your app wi`

### API-041 — Login with wrong password (auth negative)
- ❌ actual status 200
- ❌ error check failed: 'error'
- Response preview: `{"token":"QpwL5tke4Pnpja7X4","support":{"url":"https://reqres.in/go/clerk?v=la","text":"Prototyping a login flow? Add real sign-in with Clerk.","sponsored_by":"Clerk"},"_meta":{"powered_by":"ReqRes","`

### API-045 — Unknown endpoint (negative)
- ❌ actual status 401
- Response preview: `{"error":"missing_api_key","message":"The x-api-key header is required for this endpoint.","hint":"Send x-api-key for admin calls (/api/*) or Authorization: Bearer <token> for app-user calls (/app/*).`

### API-047 — Persistence check after DELETE (state)
- ❌ actual status 200
- ❌ no resource data returned: False
- Response preview: `{"data":{"id":2,"email":"janet.weaver@reqres.in","first_name":"Janet","last_name":"Weaver","avatar":"https://reqres.in/img/faces/2-image.jpg"},"support":{"url":"https://reqres.in/go/clerk?v=api","text`
