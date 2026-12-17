# Testing Projects — Rahul Chowdary Sureddi

Three portfolio projects demonstrating manual and automation testing skills. Built December 2026. Not yet published.

## 1. Manual Testing — E-commerce Web Application
Folder: `01-manual-ecommerce-testing/`
- 73 test cases (Excel + CSV), test plan, 37 scenarios, RTM (18 requirements), 8 bug reports, test design techniques, test summary with charts, interview Q&A.
- Status: complete test-design/documentation pack, ready to execute (cases marked Not Run; no fabricated execution evidence).

## 2. Manual Testing — REST API Testing (ReqRes)
Folder: `02-manual-api-testing/`
- 48 API test cases executed against the live ReqRes practice API: 32 passed / 16 failed, judged against production-grade behaviour.
- Postman collection (48 requests with assertions), runnable Python demo script, timestamped execution log, 8 defect reports + 2 observations, interview Q&A.
- Top finding: login with a wrong password returns 200 + token (High severity).

## 3. Automation Testing — Python + Playwright Framework (SauceDemo)
Folder: `03-automation-playwright-framework/`
- Page Object Model framework, 20 automated tests (login, sorting, cart, checkout), data-driven cases, screenshot on failure, HTML/JUnit reports, GitHub Actions CI file.
- Real run: 20 passed / 0 failed against a local mirror of SauceDemo (this machine could not reach the live site directly; default config targets the live site). Disclosed in the project README.

## How to use these in interviews
Each project README has a summary, key results and talking points, plus a dedicated interview Q&A file. Be ready to explain the test design choices, the defects found, and the honest limitations noted in each pack.

## 4. F1 Telemetry & Race Data Testing (Automotive / Motorsport)
Folder: `04-f1-telemetry-data-testing/`
- Manual + automated testing of real Formula 1 data (OpenF1 telemetry, Jolpica/Ergast results).
- 48 manual test cases (40 pass, 5 fail, 3 not run); 36 automated pytest tests (33 passed, 3 xfailed known defects).
- Championship points recalculation matched exactly for all 24 drivers and 10 constructors including sprint points.
- Real findings: track-temperature sensor dropout (0.0°C sample), i1_speed missing on 21.1% of laps, null country codes.
