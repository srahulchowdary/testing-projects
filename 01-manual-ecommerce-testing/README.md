# Manual Testing Project — E-commerce Web Application (SauceDemo)

**Tester:** Rahul Chowdary Sureddi · **Type:** Manual functional testing documentation pack · **Application under test:** [SauceDemo](https://www.saucedemo.com) (Swag Labs demo store)

## Objective
Demonstrate end-to-end manual testing of a realistic e-commerce flow — login, product catalogue and sorting, cart, checkout with price/tax verification, logout/session handling, and negative testing — using professional QA artefacts: a test plan, scenarios, 73 detailed test cases, a Requirement Traceability Matrix, defect reports, and a test summary report.

## Key results (design phase)
- **73 test cases** designed across 6 modules, prioritised P1–P3 and classified by type (functional, negative, boundary, UI, compatibility, security, usability, performance).
- **8 defect reports** written in standard format. SauceDemo ships seeded defect accounts (`problem_user`, `visual_user`, `performance_glitch_user`, `error_user`); defects based on those are labelled as known seeded behaviour to confirm on execution, and the rest are clearly labelled illustrative. No execution evidence is fabricated — every test case status is **Not Run** until executed.
- Price maths verified by design: item total, 8% tax and grand total have dedicated calculation test cases (e.g. $29.99 + $9.99 = $39.98, tax $3.20, total $43.18).
- Test design techniques applied: equivalence partitioning, boundary value analysis and a decision table for checkout validation (see `07_Test_Design_Techniques.md`).

## Tools & techniques
Manual black-box testing · Excel test-case workbook with filters · RTM · defect lifecycle reporting · cross-browser/compatibility matrix · equivalence partitioning, BVA, decision tables, error guessing.

## How to read this pack
| File | What it shows |
|---|---|
| `01_Test_Plan.md` | Objectives, scope, test types, entry/exit criteria, risks |
| `02_Test_Scenarios.md` | High-level scenarios mapped to test-case IDs |
| `03_Test_Cases.xlsx` / `.csv` | 73 detailed test cases (steps, data, expected results, priority, type, status) |
| `04_RTM.md` | Requirement Traceability Matrix — requirement → scenarios → test cases |
| `05_Bug_Reports.md` | 8 defect reports with severity/priority and reproduction steps |
| `06_Test_Summary_Report.md` | Metrics, coverage charts and readiness assessment |
| `07_Test_Design_Techniques.md` | EP, BVA and decision-table examples from this project |
| `08_Interview_QA_Talking_Points.md` | How I explain this project and manual-testing concepts in interviews |

## Test accounts (public demo credentials)
`standard_user`, `locked_out_user`, `problem_user`, `performance_glitch_user`, `error_user`, `visual_user` — password `secret_sauce` for all.

## Interview talking points
- Why I prioritised checkout maths and session security as P1.
- How seeded defect accounts help practise defect reporting honestly.
- How the RTM proves coverage and catches untested requirements.
- What I would automate first from this pack (login + happy-path purchase) and why.
