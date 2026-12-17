# Manual API Testing — ReqRes REST API

**By Rahul Chowdary Sureddi** · Manual testing project (Project 2 of 3)

A complete manual API test pack for the public practice API
[ReqRes](https://reqres.in): test plan, 48 executed test cases, a Postman
collection with assertions, a re-runnable Python script, a defect log and a
summary report. Every result below comes from **real HTTP requests executed
against the live API**, not from documentation.

## Key results

| Metric | Value |
|---|---|
| Test cases executed | **48** |
| Passed | **32** |
| Failed | **16** |
| Pass rate | **66.7%** |
| HTTP methods covered | GET, POST, PUT, PATCH, DELETE, OPTIONS |
| Defects / observations logged | 8 defects + 2 observations |

Happy paths are solid — CRUD, pagination maths, response schema, headers
and most auth errors behave correctly. The failures cluster exactly where a
tester should look: **input validation and state persistence**. Highlights:

- 🔴 **Login with a wrong password returns 200 + token** (API-041)
- 🟠 Creating a user with an empty body, blank fields, wrong data types or
  a 500-character name all return **201 Created** (API-022–026)
- 🟠 Updating/deleting a non-existent user reports success (API-031/032/034)
- 🟡 A deleted user can still be fetched — writes are simulated (API-047)
- 🟡 Invalid pagination (`page=abc`, `page=0`, `page=-1`) is silently
  ignored instead of rejected (API-006–008)

> ReqRes is a fake practice API, so several findings are known limitations.
> Each one is triaged as such in the defect log — the testing skill on show
> is designing cases against production-grade expectations and reporting
> honestly, not inflating the pass rate.

## What's inside

| File | Description |
|---|---|
| `docs/test-plan.md` | Scope, approach, techniques, entry/exit criteria, risks |
| `test-cases/api-test-cases.xlsx` | 48 test cases with actual results (also `.csv` / `.md`) |
| `postman/ReqRes-Manual-API-Testing.postman_collection.json` | Importable Postman collection, `pm.test` assertions on all 48 requests |
| `scripts/run_api_tests.py` | Stdlib-only Python runner — re-executes all cases live |
| `results/execution-log.md` / `.json` | Timestamped evidence: status codes, response times, check-by-check results |
| `results/test-summary-report.md` | Pass/fail metrics by method and priority, conclusion |
| `defects/defect-log.md` | 8 bug reports + 2 observations with severity and repro steps |

## How to run it

**Postman:** Import the collection JSON, then run requests individually or
with the Collection Runner. The `baseUrl` variable is preset to
`https://reqres.in`.

**Python (no installs needed):**

```bash
python3 scripts/run_api_tests.py              # all 48 cases, rate-limit safe
python3 scripts/run_api_tests.py --only API-041   # single case
python3 scripts/run_api_tests.py --strict     # exit 1 if anything fails
```

The runner throttles requests because ReqRes rate-limits to ~20/minute —
itself one of the logged observations.

## Tools & skills demonstrated

Manual API testing · Postman (collections, `pm.test` assertions) · REST
concepts (methods, status codes, headers, CORS) · schema validation ·
negative & boundary testing · pagination testing · auth testing · defect
reporting · test documentation (plan, cases, summary) · Python `urllib`
for repeatable execution

