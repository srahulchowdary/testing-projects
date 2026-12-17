# Interview Q&A — API Testing (based on this project)

**Q1. What is API testing, and how is it different from UI testing?**
API testing verifies the business logic layer directly — sending requests and
validating status codes, response body/schema, headers and error handling —
without a browser. It is faster, more stable and finds defects earlier than
UI testing, which checks what the user sees. In this project I tested ReqRes
endpoints directly with Postman and a Python runner.

**Q2. Which HTTP methods did you test, and what does each do?**
GET (read), POST (create), PUT (full update), PATCH (partial update),
DELETE (remove), plus OPTIONS for CORS preflight. Example: `POST /api/users`
returned **201 Created** with a server-generated `id` and `createdAt`.

**Q3. Explain the status codes you verified.**
200 OK (successful GET/PUT/PATCH/login), 201 Created (POST create),
204 No Content (DELETE), 400 Bad Request (missing password, malformed JSON),
401 Unauthorized (invalid credentials), 404 Not Found (unknown user ID),
405 Method Not Allowed, 415 Unsupported Media Type. Rule of thumb: 2xx
success, 4xx client error, 5xx server error — a 500 on bad input is always
a bug.

**Q4. How do you validate a response beyond the status code?**
Three layers: (1) **schema** — fields exist with correct data types
(`id` is an integer, `email` matches an email pattern, `avatar` is a URL);
(2) **data correctness** — values match expectations (user 2 is Janet Weaver,
page 2 starts at id 7); (3) **headers** — `Content-Type: application/json`,
CORS headers. A 200 with wrong data is still a failure.

**Q5. How did you test pagination?**
First page, second page, custom `per_page`, page size equal to total records,
page beyond the last (empty array, not a crash), and invalid values
(`page=abc`, `page=0`, `page=-1`). I also cross-checked the maths:
`total=12`, `per_page=6` ⇒ `total_pages=2`.

**Q6. How do you test authentication APIs?**
Positive: valid login/register returns a token. Negative: missing password
(400 "Missing password"), unknown email, malformed email, and wrong password
— which should be 401 with no token. In this project the wrong-password case
actually **failed**: ReqRes issued a token anyway, which I logged as a
high-severity observation (a real API must never do that).

**Q7. What negative/boundary cases did you include?**
Empty body, blank strings, missing required field, wrong data types
(`name: 123`), a 500-character name, malformed JSON, wrong Content-Type,
zero/negative/non-numeric IDs, unknown endpoint, unsupported method.

**Q8. Postman vs automation — when do you use which?**
Postman for exploration, one-off checks and sharing collections with the team;
its `pm.test` scripts assert status/schema per request. Automation (here,
Python + `urllib`; in a job, pytest/requests or Rest Assured) for regression:
the same 48 cases re-run in CI on every build with a recorded report. Manual
API testing finds the issues; automation stops them coming back.

**Q9. What defects did you find in this project?**
The fake API accepts empty/invalid creates with 201, updates and deletes
non-existent users successfully, ignores invalid pagination values, does not
persist writes (a deleted user can still be fetched), and issues a login
token for a wrong password. Each is written up with severity, steps to
reproduce, expected vs actual, and a note that some are practice-API
limitations rather than product bugs.

**Q10. How do you write a good API bug report?**
Title, endpoint + method, environment, steps to reproduce (exact request),
expected result, actual result (status + body), severity/priority, and
evidence (request/response or execution-log line). Example from this project:
"POST /api/login returns 200 + token for wrong password — expected 401."

**Q11. What is idempotency, and which methods are idempotent?**
Repeating the same request has the same effect as doing it once. GET, PUT
and DELETE are idempotent; POST and PATCH generally are not. That is why a
second DELETE may legitimately return 204 or 404 depending on API design —
the key is the behaviour is documented and consistent.

**Q12. How would you test an API with no documentation?**
Explore with Postman/curl, infer resources and methods, probe error cases,
check headers for hints (rate-limit, docs links), then build a test matrix:
happy path, validation, auth, pagination, error formats — exactly the
structure of this test pack.

**Q13. What did you learn about rate limiting?**
ReqRes allows roughly 20 requests/minute and drops connections beyond that.
My runner throttles requests, retries transport errors, and records attempts
— and the `RateLimit-*` response headers tell you the budget before you hit
it. Always check those headers when an API starts failing intermittently.
