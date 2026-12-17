#!/usr/bin/env python3
"""
Manual API test pack runner — ReqRes practice API (https://reqres.in)

Stdlib only (urllib). Executes every test case for real, checks status code,
response body/schema, headers and negative/boundary behaviour, then writes:
  results/execution-log.json
  results/execution-log.md

Usage:
  python3 scripts/run_api_tests.py            # throttled (ReqRes rate-limits ~20 req/min)
  python3 scripts/run_api_tests.py --fast     # no throttle (may hit rate limits)
  python3 scripts/run_api_tests.py --strict   # exit 1 if any case fails

Expected results describe how a production API *should* behave. ReqRes is a
fake/practice API, so some negative cases fail on purpose — those failures are
documented as defects/observations in defects/defect-log.md.
"""

import argparse
import json
import re
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

BASE_URL = "https://reqres.in"
PROJECT_ROOT = Path(__file__).resolve().parent.parent

# ---------------------------------------------------------------------------
# Test cases
# checks: list of dicts, types:
#   {"type": "json_equals", "path": "data.id", "value": 2}
#   {"type": "json_exists", "path": "token"}
#   {"type": "json_type",   "path": "data", "value": "list"}
#   {"type": "json_len",    "path": "data", "value": 6}
#   {"type": "json_matches","path": "data.email", "value": r"^[^@\s]+@[^@\s]+\.[^@\s]+$"}
#   {"type": "body_empty"}
#   {"type": "header_contains", "path": "Content-Type", "value": "application/json"}
#   {"type": "response_time_lt", "value": 5000}   # milliseconds
# ---------------------------------------------------------------------------

def C(cid, endpoint, method, scenario, request_data, expected_status, checks_text,
      priority, checks, headers=None, raw_body=None):
    return {
        "id": cid, "endpoint": endpoint, "method": method, "scenario": scenario,
        "request_data": request_data, "expected_status": expected_status,
        "expected_checks": checks_text, "priority": priority, "checks": checks,
        "headers": headers or {}, "raw_body": raw_body,
    }

CASES = [
    # --- GET list / pagination -------------------------------------------
    C("API-001", "/api/users?page=2", "GET", "List users, page 2",
      "Query: page=2", 200,
      "page=2, per_page=6, total=12, total_pages=2, data has 6 users, first id=7",
      "High",
      [{"type": "json_equals", "path": "page", "value": 2},
       {"type": "json_equals", "path": "per_page", "value": 6},
       {"type": "json_equals", "path": "total", "value": 12},
       {"type": "json_equals", "path": "total_pages", "value": 2},
       {"type": "json_len", "path": "data", "value": 6},
       {"type": "json_equals", "path": "data.0.id", "value": 7}]),
    C("API-002", "/api/users?page=1", "GET", "List users, page 1 (pagination start)",
      "Query: page=1", 200, "page=1, 6 users, first id=1", "High",
      [{"type": "json_equals", "path": "page", "value": 1},
       {"type": "json_len", "path": "data", "value": 6},
       {"type": "json_equals", "path": "data.0.id", "value": 1}]),
    C("API-003", "/api/users?per_page=3", "GET", "Custom page size",
      "Query: per_page=3", 200, "per_page=3, total_pages=4, 3 users returned", "Medium",
      [{"type": "json_equals", "path": "per_page", "value": 3},
       {"type": "json_equals", "path": "total_pages", "value": 4},
       {"type": "json_len", "path": "data", "value": 3}]),
    C("API-004", "/api/users?per_page=12", "GET", "Page size equals total records",
      "Query: per_page=12", 200, "All 12 users on one page, total_pages=1", "Medium",
      [{"type": "json_len", "path": "data", "value": 12},
       {"type": "json_equals", "path": "total_pages", "value": 1}]),
    C("API-005", "/api/users?page=99", "GET", "Page beyond last page (boundary)",
      "Query: page=99", 200, "Empty data array, total still 12, no crash", "Medium",
      [{"type": "json_len", "path": "data", "value": 0},
       {"type": "json_equals", "path": "total", "value": 12}]),
    C("API-006", "/api/users?page=abc", "GET", "Non-numeric page value (negative)",
      "Query: page=abc", 400, "Validation error for invalid page parameter", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-007", "/api/users?page=0", "GET", "Page zero (boundary)",
      "Query: page=0", 400, "Validation error; pages are 1-based", "Low",
      [{"type": "json_exists", "path": "error"}]),
    C("API-008", "/api/users?page=-1", "GET", "Negative page value (negative)",
      "Query: page=-1", 400, "Validation error for negative page", "Low",
      [{"type": "json_exists", "path": "error"}]),
    C("API-009", "/api/users", "GET", "List users, no query params (defaults)",
      "No params", 200, "Defaults to page=1, per_page=6", "High",
      [{"type": "json_equals", "path": "page", "value": 1},
       {"type": "json_equals", "path": "per_page", "value": 6}]),

    # --- GET single / schema / headers ------------------------------------
    C("API-010", "/api/users/2", "GET", "Get single user by valid ID",
      "Path id=2", 200,
      "data.id=2, email janet.weaver@reqres.in, first/last name and avatar present",
      "High",
      [{"type": "json_equals", "path": "data.id", "value": 2},
       {"type": "json_equals", "path": "data.email", "value": "janet.weaver@reqres.in"},
       {"type": "json_exists", "path": "data.first_name"},
       {"type": "json_exists", "path": "data.last_name"},
       {"type": "json_exists", "path": "data.avatar"}]),
    C("API-011", "/api/users/1", "GET", "Schema & data-type validation of user object",
      "Path id=1", 200,
      "id is int, email matches email pattern, names are strings, avatar is a URL",
      "High",
      [{"type": "json_type", "path": "data.id", "value": "int"},
       {"type": "json_matches", "path": "data.email",
        "value": r"^[^@\s]+@[^@\s]+\.[^@\s]+$"},
       {"type": "json_type", "path": "data.first_name", "value": "str"},
       {"type": "json_matches", "path": "data.avatar", "value": r"^https://.+"}]),
    C("API-012", "/api/users/2", "GET", "Response headers on success",
      "Path id=2", 200,
      "Content-Type is application/json, CORS allows any origin", "Medium",
      [{"type": "header_contains", "path": "Content-Type", "value": "application/json"},
       {"type": "header_contains", "path": "Access-Control-Allow-Origin", "value": "*"}]),
    C("API-013", "/api/users/23", "GET", "Non-existent user ID (negative)",
      "Path id=23", 404, "404 with empty/error body, no user data", "High",
      [{"type": "body_empty_or_no_data"}]),
    C("API-014", "/api/users/0", "GET", "User ID zero (boundary)",
      "Path id=0", 404, "404, no user data", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-015", "/api/users/-1", "GET", "Negative user ID (negative)",
      "Path id=-1", 404, "404, no user data", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-016", "/api/users/abc", "GET", "Non-numeric user ID (negative)",
      "Path id=abc", 404, "404 (or 400), no user data, no 500 crash", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-017", "/api/unknown", "GET", "List resource (colours) collection",
      "No params", 200, "Paginated list, first item cerulean 2000", "Low",
      [{"type": "json_equals", "path": "data.0.name", "value": "cerulean"},
       {"type": "json_equals", "path": "data.0.year", "value": 2000}]),
    C("API-018", "/api/unknown/2", "GET", "Get single resource by ID",
      "Path id=2", 200, "fuchsia rose, colour #C74375, pantone 17-2031", "Low",
      [{"type": "json_equals", "path": "data.name", "value": "fuchsia rose"},
       {"type": "json_equals", "path": "data.color", "value": "#C74375"},
       {"type": "json_equals", "path": "data.pantone_value", "value": "17-2031"}]),
    C("API-019", "/api/unknown/23", "GET", "Non-existent resource ID (negative)",
      "Path id=23", 404, "404, no data", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-020", "/api/users?delay=2", "GET", "Delayed response handling",
      "Query: delay=2", 200,
      "Responds 200 after ~2s delay, still within 8s timeout", "Low",
      [{"type": "json_exists", "path": "data"},
       {"type": "response_time_lt", "value": 8000}]),

    # --- POST create --------------------------------------------------------
    C("API-021", "/api/users", "POST", "Create user with valid data",
      '{"name": "Rahul Sureddi", "job": "QA Engineer"}', 201,
      "201, echoes name/job, server id and createdAt timestamp present", "High",
      [{"type": "json_equals", "path": "name", "value": "Rahul Sureddi"},
       {"type": "json_equals", "path": "job", "value": "QA Engineer"},
       {"type": "json_exists", "path": "id"},
       {"type": "json_exists", "path": "createdAt"}]),
    C("API-022", "/api/users", "POST", "Create user with empty body (negative)",
      "{}", 400, "Validation error: name/job are required", "High",
      [{"type": "json_exists", "path": "error"}]),
    C("API-023", "/api/users", "POST", "Create user with blank strings (negative)",
      '{"name": "", "job": ""}', 400, "Validation error for blank fields", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-024", "/api/users", "POST", "Create user missing job field (negative)",
      '{"name": "Rahul"}', 400, "Validation error: job is required", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-025", "/api/users", "POST", "Create user with wrong data types (negative)",
      '{"name": 123, "job": true}', 400,
      "Validation error: name/job must be strings", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-026", "/api/users", "POST", "Create user with very long name (boundary)",
      '{"name": "<500 chars>", "job": "QA"}', 400,
      "Validation error or documented length limit enforced", "Low",
      [{"type": "json_exists", "path": "error"}],
      raw_body=None),
    C("API-027", "/api/users", "POST", "Malformed JSON body (negative)",
      "{invalid json", 400, "400 with invalid_json style error, no 500", "High",
      [{"type": "json_exists", "path": "error"}],
      headers={"Content-Type": "application/json"}, raw_body="{invalid json"),
    C("API-028", "/api/users", "POST", "Wrong Content-Type (negative)",
      "name=Rahul&job=QA as text/plain", 415,
      "415 Unsupported Media Type (or 400)", "Medium",
      [{"type": "json_exists", "path": "error"}],
      headers={"Content-Type": "text/plain"}, raw_body="name=Rahul&job=QA"),

    # --- PUT / PATCH / DELETE ----------------------------------------------
    C("API-029", "/api/users/2", "PUT", "Full update of existing user",
      '{"name": "Rahul Sureddi", "job": "Senior QA Engineer"}', 200,
      "200, echoes updated fields, updatedAt present", "High",
      [{"type": "json_equals", "path": "name", "value": "Rahul Sureddi"},
       {"type": "json_equals", "path": "job", "value": "Senior QA Engineer"},
       {"type": "json_exists", "path": "updatedAt"}]),
    C("API-030", "/api/users/2", "PATCH", "Partial update of existing user",
      '{"job": "Automation Tester"}', 200,
      "200, job updated, updatedAt present", "High",
      [{"type": "json_equals", "path": "job", "value": "Automation Tester"},
       {"type": "json_exists", "path": "updatedAt"}]),
    C("API-031", "/api/users/999", "PUT", "Update non-existent user (negative)",
      '{"name": "Ghost", "job": "Nobody"}', 404,
      "404: cannot update a user that does not exist", "High",
      [{"type": "body_empty_or_no_data"}]),
    C("API-032", "/api/users/999", "PATCH", "Partial-update non-existent user (negative)",
      '{"job": "Nobody"}', 404, "404 for unknown ID", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-033", "/api/users/2", "DELETE", "Delete existing user",
      "Path id=2", 204, "204 No Content, empty body", "High",
      [{"type": "body_empty"}]),
    C("API-034", "/api/users/999", "DELETE", "Delete non-existent user (negative)",
      "Path id=999", 404, "404 (or documented idempotent 204)", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-035", "/api/users/2", "POST", "Unsupported method on user resource (negative)",
      '{"name": "x"}', 405, "405 Method Not Allowed", "Medium",
      [{"type": "json_exists", "path": "error"}]),

    # --- Auth: register / login ---------------------------------------------
    C("API-036", "/api/register", "POST", "Register with valid defined user",
      '{"email": "eve.holt@reqres.in", "password": "pistol"}', 200,
      "200 with numeric id and auth token", "High",
      [{"type": "json_type", "path": "id", "value": "int"},
       {"type": "json_exists", "path": "token"}]),
    C("API-037", "/api/register", "POST", "Register without password (negative)",
      '{"email": "eve.holt@reqres.in"}', 400,
      "400 error: Missing password", "High",
      [{"type": "json_equals", "path": "error", "value": "Missing password"}]),
    C("API-038", "/api/register", "POST", "Register with undefined email (negative)",
      '{"email": "unknown@example.com", "password": "pistol"}', 400,
      "400 error explaining only defined users can register", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-039", "/api/login", "POST", "Login with valid credentials",
      '{"email": "eve.holt@reqres.in", "password": "cityslicka"}', 200,
      "200 with auth token", "High",
      [{"type": "json_exists", "path": "token"}]),
    C("API-040", "/api/login", "POST", "Login without password (negative)",
      '{"email": "eve.holt@reqres.in"}', 400,
      "400 error: Missing password", "High",
      [{"type": "json_equals", "path": "error", "value": "Missing password"}]),
    C("API-041", "/api/login", "POST", "Login with wrong password (auth negative)",
      '{"email": "eve.holt@reqres.in", "password": "wrong-password"}', 401,
      "401 Unauthorized, no token issued", "High",
      [{"type": "json_exists", "path": "error"}]),
    C("API-042", "/api/login", "POST", "Login with unknown email (auth negative)",
      '{"email": "nobody@example.com", "password": "x"}', 400,
      "400/401 error, no token issued", "High",
      [{"type": "json_exists", "path": "error"}]),
    C("API-043", "/api/login", "POST", "Login with malformed email (negative)",
      '{"email": "not-an-email", "password": "x"}', 400,
      "400 validation error, no token", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-044", "/api/users/2", "GET", "Invalid bearer token handling (auth)",
      "Header: Authorization: Bearer invalid-token", 401,
      "401 for invalid credentials (API must not silently accept them)", "Medium",
      [{"type": "json_exists", "path": "error"}],
      headers={"Authorization": "Bearer invalid-token"}),

    # --- Misc: unknown route, CORS, persistence, performance ----------------
    C("API-045", "/api/nonexistent-endpoint", "GET", "Unknown endpoint (negative)",
      "Path /api/nonexistent-endpoint", 404,
      "404 Not Found for undefined route", "Medium",
      [{"type": "json_exists", "path": "error"}]),
    C("API-046", "/api/users", "OPTIONS", "CORS preflight request",
      "Origin + Access-Control-Request-Method: GET", 204,
      "204/200 with Access-Control-Allow-Origin header", "Low",
      [{"type": "header_contains", "path": "Access-Control-Allow-Origin", "value": "*"}],
      headers={"Origin": "https://example.com",
               "Access-Control-Request-Method": "GET"}),
    C("API-047", "/api/users/2", "GET", "Persistence check after DELETE (state)",
      "GET user 2 after API-033 deleted it", 404,
      "Deleted user stays deleted (real APIs persist state)", "Medium",
      [{"type": "body_empty_or_no_data"}]),
    C("API-048", "/api/users/2", "GET", "Response time sanity (performance smoke)",
      "Path id=2", 200, "Responds within 3000 ms", "Low",
      [{"type": "response_time_lt", "value": 3000}]),
]

# Long-name case body is generated to keep this file readable.
for _case in CASES:
    if _case["id"] == "API-026":
        _case["raw_body"] = json.dumps({"name": "R" * 500, "job": "QA"})


def get_path(obj, path):
    cur = obj
    for part in path.split("."):
        if isinstance(cur, list):
            cur = cur[int(part)]
        elif isinstance(cur, dict):
            cur = cur[part]
        else:
            raise KeyError(path)
    return cur


def run_check(check, status, headers, body_text, parsed, elapsed_ms):
    """Return (passed: bool, detail: str)."""
    t = check["type"]
    try:
        if t == "body_empty":
            ok = body_text.strip() == ""
            return ok, f"body empty: {ok} (len={len(body_text)})"
        if t == "body_empty_or_no_data":
            ok = body_text.strip() in ("", "{}") or (
                isinstance(parsed, dict) and "data" not in parsed)
            return ok, f"no resource data returned: {ok}"
        if t == "header_contains":
            actual = headers.get(check["path"], "")
            ok = check["value"].lower() in actual.lower()
            return ok, f"{check['path']}={actual!r} contains {check['value']!r}: {ok}"
        if t == "response_time_lt":
            ok = elapsed_ms < check["value"]
            return ok, f"response time {elapsed_ms:.0f} ms < {check['value']} ms: {ok}"
        value = get_path(parsed, check["path"])
        if t == "json_exists":
            return True, f"{check['path']} exists ({value!r:.60})"
        if t == "json_equals":
            ok = value == check["value"]
            return ok, f"{check['path']}={value!r} == {check['value']!r}: {ok}"
        if t == "json_len":
            ok = len(value) == check["value"]
            return ok, f"len({check['path']})={len(value)} == {check['value']}: {ok}"
        if t == "json_type":
            type_map = {"int": int, "str": str, "list": list, "dict": dict,
                        "float": float, "bool": bool}
            ok = isinstance(value, type_map[check["value"]]) and not (
                check["value"] == "int" and isinstance(value, bool))
            return ok, f"{check['path']} type {type(value).__name__} == {check['value']}: {ok}"
        if t == "json_matches":
            ok = bool(re.match(check["value"], str(value)))
            return ok, f"{check['path']}={value!r} matches pattern: {ok}"
        return False, f"unknown check type {t}"
    except Exception as exc:  # missing path etc.
        return False, f"{check.get('path', t)} check failed: {exc}"


def execute_case(case, timeout=20):
    url = BASE_URL + case["endpoint"]
    headers = {"User-Agent": "Rahul-API-TestPack/1.0", "Accept": "application/json",
               "Connection": "close"}
    headers.update(case["headers"])
    body = None
    if case["raw_body"] is not None:
        body = case["raw_body"].encode()
        headers.setdefault("Content-Type", "application/json")
    elif case["method"] in ("POST", "PUT", "PATCH"):
        # request_data holds the JSON payload for write cases
        try:
            payload = json.loads(case["request_data"])
            body = json.dumps(payload).encode()
            headers.setdefault("Content-Type", "application/json")
        except (ValueError, TypeError):
            body = None

    last_error = None
    for attempt in range(1, 4):
        req = urllib.request.Request(url, data=body, method=case["method"],
                                     headers=headers)
        start = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                status = resp.status
                resp_headers = {k: v for k, v in resp.headers.items()}
                body_text = resp.read().decode("utf-8", "replace")
            break
        except urllib.error.HTTPError as err:
            status = err.code
            resp_headers = {k: v for k, v in err.headers.items()} if err.headers else {}
            try:
                body_text = err.read().decode("utf-8", "replace")
            except Exception:
                body_text = ""
            break
        except Exception as exc:  # connection reset / rate limit drops
            last_error = repr(exc)
            time.sleep(6 * attempt)
    else:
        return {"status": None, "headers": {}, "body": "", "elapsed_ms": 0,
                "attempts": 3, "error": last_error}

    elapsed_ms = (time.perf_counter() - start) * 1000
    return {"status": status, "headers": resp_headers, "body": body_text,
            "elapsed_ms": round(elapsed_ms, 1), "attempts": attempt, "error": None}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fast", action="store_true",
                        help="skip the 4.5s throttle between requests")
    parser.add_argument("--strict", action="store_true",
                        help="exit 1 if any case fails")
    parser.add_argument("--only", default=None,
                        help="comma-separated case IDs to run, e.g. API-011,API-025")
    parser.add_argument("--merge", action="store_true",
                        help="merge these results into the existing execution log")
    parser.add_argument("--delay", type=float, default=4.5,
                        help="seconds between requests (default 4.5, rate-limit safe)")
    args = parser.parse_args()

    started = datetime.now(timezone.utc)
    cases = CASES
    if args.only:
        wanted = {x.strip() for x in args.only.split(",")}
        cases = [c for c in CASES if c["id"] in wanted]
    results = []
    print(f"Running {len(cases)} API test cases against {BASE_URL} "
          f"({'fast' if args.fast else f'throttled {args.delay}s'}) ...")
    for i, case in enumerate(cases):
        if i and not args.fast:
            time.sleep(args.delay)
        ts = datetime.now(timezone.utc).isoformat()
        outcome = execute_case(case)
        try:
            parsed = json.loads(outcome["body"]) if outcome["body"].strip() else None
        except ValueError:
            parsed = None

        check_results = []
        status_ok = outcome["status"] == case["expected_status"]
        check_results.append({
            "check": f"status == {case['expected_status']}",
            "passed": status_ok,
            "detail": f"actual status {outcome['status']}",
        })
        # API-028 accepts 415 or 400 as a correct rejection.
        if case["id"] == "API-028" and outcome["status"] in (400, 415):
            check_results[0]["passed"] = True
            check_results[0]["detail"] += " (400/415 both acceptable)"
        if case["id"] == "API-042" and outcome["status"] in (400, 401):
            check_results[0]["passed"] = True
            check_results[0]["detail"] += " (400/401 both acceptable)"

        for check in case["checks"]:
            passed, detail = run_check(check, outcome["status"], outcome["headers"],
                                       outcome["body"], parsed, outcome["elapsed_ms"])
            check_results.append({"check": check["type"] + ":" + check.get("path", ""),
                                  "passed": passed, "detail": detail})

        passed_all = all(c["passed"] for c in check_results) and not outcome["error"]
        results.append({
            "id": case["id"], "endpoint": case["endpoint"], "method": case["method"],
            "scenario": case["scenario"], "priority": case["priority"],
            "expected_status": case["expected_status"],
            "actual_status": outcome["status"],
            "result": "PASS" if passed_all else "FAIL",
            "response_time_ms": outcome["elapsed_ms"],
            "attempts": outcome["attempts"], "error": outcome["error"],
            "executed_at_utc": ts,
            "response_body_preview": outcome["body"][:400],
            "checks": check_results,
        })
        print(f"  {case['id']} {case['method']:7s} {case['endpoint']:32s} "
              f"expected {case['expected_status']} actual {outcome['status']} "
              f"-> {'PASS' if passed_all else 'FAIL'}")

    if args.merge and (PROJECT_ROOT / "results/execution-log.json").exists():
        old = json.loads((PROJECT_ROOT / "results/execution-log.json").read_text())
        merged = {r["id"]: r for r in old["results"]}
        merged.update({r["id"]: r for r in results})
        results = [merged[k] for k in sorted(merged)]
        started = datetime.fromisoformat(old["started_at_utc"])
    passed = sum(1 for r in results if r["result"] == "PASS")
    failed = len(results) - passed
    finished = datetime.now(timezone.utc)
    log = {
        "api_under_test": BASE_URL,
        "executed_by": "scripts/run_api_tests.py (Python stdlib urllib)",
        "started_at_utc": started.isoformat(),
        "finished_at_utc": finished.isoformat(),
        "total_cases": len(results), "passed": passed, "failed": failed,
        "pass_rate_percent": round(100 * passed / len(results), 1),
        "results": results,
    }
    results_dir = PROJECT_ROOT / "results"
    results_dir.mkdir(exist_ok=True)
    (results_dir / "execution-log.json").write_text(json.dumps(log, indent=2))

    lines = [
        "# API Test Execution Log", "",
        f"- **API under test:** {BASE_URL}",
        f"- **Executed:** {started.isoformat()} to {finished.isoformat()} (UTC)",
        f"- **Runner:** `scripts/run_api_tests.py` (Python stdlib `urllib`)",
        f"- **Result:** {passed} passed / {failed} failed / {len(results)} total "
        f"({log['pass_rate_percent']}% pass rate)", "",
        "| ID | Method | Endpoint | Expected | Actual | Time (ms) | Result |",
        "|---|---|---|---|---|---|---|",
    ]
    for r in results:
        lines.append(f"| {r['id']} | {r['method']} | `{r['endpoint']}` | "
                     f"{r['expected_status']} | {r['actual_status']} | "
                     f"{r['response_time_ms']} | {r['result']} |")
    lines += ["", "## Failed checks detail", ""]
    for r in results:
        if r["result"] == "FAIL":
            lines.append(f"### {r['id']} — {r['scenario']}")
            for c in r["checks"]:
                if not c["passed"]:
                    lines.append(f"- ❌ {c['detail']}")
            if r["error"]:
                lines.append(f"- ❌ transport error: {r['error']}")
            lines.append(f"- Response preview: `{r['response_body_preview'][:200]}`")
            lines.append("")
    (results_dir / "execution-log.md").write_text("\n".join(lines))

    print(f"\nDone: {passed} passed, {failed} failed, {len(results)} total "
          f"({log['pass_rate_percent']}%). Logs in results/")
    if args.strict and failed:
        sys.exit(1)


if __name__ == "__main__":
    main()
