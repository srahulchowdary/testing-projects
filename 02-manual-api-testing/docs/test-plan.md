# API Test Plan — ReqRes Practice API

**Author:** Rahul Chowdary Sureddi
**API under test:** ReqRes (https://reqres.in) — a public practice REST API
**Test type:** Manual API testing, executed and recorded; re-runnable via a Python (stdlib) script and a Postman collection

## 1. Objective

Verify that the ReqRes REST API behaves correctly for user and resource
operations — correct status codes, response schema and data, pagination,
authentication error handling, and graceful rejection of invalid input.
Negative cases are judged against how a production API *should* behave, so
known fake-API shortcuts surface as documented defects/observations rather
than being silently accepted.

## 2. Scope

**In scope**

- `GET /api/users` (list, pagination, page-size, boundary pages)
- `GET /api/users/{id}` (valid, missing, zero, negative, non-numeric IDs)
- `GET /api/unknown` and `/api/unknown/{id}` (second resource type)
- `POST /api/users` (create: valid, empty, blank, missing field, wrong types,
  oversized input, malformed JSON, wrong Content-Type)
- `PUT` / `PATCH /api/users/{id}` (full/partial update, unknown ID)
- `DELETE /api/users/{id}` (existing, unknown ID, persistence check)
- `POST /api/register`, `POST /api/login` (success and auth failures)
- Headers (Content-Type, CORS), unknown routes, unsupported methods,
  delayed responses, response-time smoke check

**Out of scope**

- Load/stress testing (the API rate-limits to ~20 requests/minute)
- Security penetration testing
- Real persistence/concurrency behaviour (ReqRes is a fake API; writes are
  simulated, which is itself recorded as an observation)

## 3. Test approach

| Technique | Where used |
|---|---|
| Positive testing | Valid CRUD and auth flows (API-001, 010, 021, 029, 030, 033, 036, 039) |
| Negative testing | Invalid IDs, missing fields, wrong password, malformed JSON (API-013, 022, 027, 037, 041) |
| Boundary value analysis | page=0/1/99, id=0/-1, 500-character name (API-005, 007, 008, 014, 026) |
| Schema validation | Field presence, data types, email/URL patterns (API-011) |
| Status-code verification | 200/201/204/400/401/404/405/415 expectations on every case |
| Header verification | Content-Type, CORS, preflight (API-012, 046) |
| Error guessing | Wrong Content-Type, invalid bearer token, unknown route (API-028, 044, 045) |

## 4. Tools

- **Postman** — manual exploration; collection exported to
  `postman/ReqRes-Manual-API-Testing.postman_collection.json` with
  JavaScript test assertions (`pm.test`) on every request.
- **Python 3 (stdlib `urllib` only)** — `scripts/run_api_tests.py` re-executes
  all 48 cases, records real status codes/response times, and writes the
  execution log. No third-party packages needed.
- **Excel** — `test-cases/api-test-cases.xlsx` for the formal test-case sheet
  (also provided as CSV and Markdown).

## 5. Entry / exit criteria

- **Entry:** API reachable (verified with live requests before test design);
  test data known (defined users such as `eve.holt@reqres.in`).
- **Exit:** all 48 cases executed with recorded actual results; every failure
  triaged into the defect/observation log with severity; summary report
  published with pass/fail metrics.

## 6. Risks & limitations

- ReqRes is a **fake API**: creates/updates/deletes are simulated and not
  persisted, and some validation a real API would enforce is absent. These
  are logged as practice-API limitations, not product bugs.
- **Rate limiting** (~20 requests/minute) can drop connections; the runner
  throttles to one request per 3.2 s and retries transport errors up to
  3 times, recording attempts per case.
- Auth is simulated: tokens are static and not real JWTs.

## 7. Deliverables

README, this test plan, 48 test cases (Excel/CSV/Markdown), Postman
collection, executable runner script, execution log (JSON + Markdown),
defect/observation log, test summary report, interview Q&A.
