# Test Summary Report — Manual API Testing (ReqRes)

| | |
|---|---|
| **Tester** | Rahul Chowdary Sureddi |
| **API under test** | https://reqres.in (public practice REST API) |
| **Execution date** | 2026-12-17T03:57:51.000236+00:00 → 2026-12-17T04:06:29.918817+00:00 (UTC) |
| **Execution method** | All 48 cases executed live via `scripts/run_api_tests.py` (Python stdlib `urllib`); identical requests/assertions exported as a Postman collection |
| **Overall result** | **32 passed / 16 failed / 48 total — 66.7% pass rate** |

## Results by HTTP method

| Method | Passed | Total |
|---|---|---|
| DELETE | 1 | 2 |
| GET | 19 | 24 |
| OPTIONS | 1 | 1 |
| PATCH | 1 | 2 |
| POST | 9 | 17 |
| PUT | 1 | 2 |

## Results by priority

| Priority | Passed | Total |
|---|---|---|
| High | 16 | 19 |
| Medium | 11 | 21 |
| Low | 5 | 8 |

## Performance smoke

Median response time **492 ms**, slowest successful response
**2450 ms** (excluding the deliberate `?delay=2` case). ReqRes
rate-limits to roughly 20 requests/minute; the runner throttles and retries,
recording attempts per case in the execution log.

## Failed cases (16)

- **API-006** GET `/api/users?page=abc` — Non-numeric page value (negative): expected HTTP 400, actual HTTP 200
- **API-007** GET `/api/users?page=0` — Page zero (boundary): expected HTTP 400, actual HTTP 200
- **API-008** GET `/api/users?page=-1` — Negative page value (negative): expected HTTP 400, actual HTTP 200
- **API-022** POST `/api/users` — Create user with empty body (negative): expected HTTP 400, actual HTTP 201
- **API-023** POST `/api/users` — Create user with blank strings (negative): expected HTTP 400, actual HTTP 201
- **API-024** POST `/api/users` — Create user missing job field (negative): expected HTTP 400, actual HTTP 201
- **API-025** POST `/api/users` — Create user with wrong data types (negative): expected HTTP 400, actual HTTP 201
- **API-026** POST `/api/users` — Create user with very long name (boundary): expected HTTP 400, actual HTTP 201
- **API-028** POST `/api/users` — Wrong Content-Type (negative): expected HTTP 415, actual HTTP 201
- **API-031** PUT `/api/users/999` — Update non-existent user (negative): expected HTTP 404, actual HTTP 200
- **API-032** PATCH `/api/users/999` — Partial-update non-existent user (negative): expected HTTP 404, actual HTTP 200
- **API-034** DELETE `/api/users/999` — Delete non-existent user (negative): expected HTTP 404, actual HTTP 204
- **API-035** POST `/api/users/2` — Unsupported method on user resource (negative): expected HTTP 405, actual HTTP 201
- **API-041** POST `/api/login` — Login with wrong password (auth negative): expected HTTP 401, actual HTTP 200
- **API-045** GET `/api/nonexistent-endpoint` — Unknown endpoint (negative): expected HTTP 404, actual HTTP 401
- **API-047** GET `/api/users/2` — Persistence check after DELETE (state): expected HTTP 404, actual HTTP 200

Every failure is triaged in `defects/defect-log.md`. The pattern is
consistent: happy paths, schema, pagination maths and most auth errors are
correct, while input validation and state persistence — the things a fake
practice API deliberately simulates — are missing. The most serious finding
is **API-041**: login with a wrong password returns 200 with a token.

## Conclusion

Core CRUD, pagination, schema and header behaviour are solid. The API is
fit for its purpose as a practice/teaching API, but it must not be treated
as a reference for validation, authentication or persistence behaviour.
Recommended next steps for a real product API: enforce required-field and
type validation (400), return 404 for updates/deletes of unknown IDs,
reject invalid pagination parameters, verify passwords before issuing
tokens, and persist writes.
