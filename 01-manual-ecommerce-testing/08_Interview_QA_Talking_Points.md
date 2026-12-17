# Interview Q&A and Talking Points — Manual E-commerce Testing Project

## 60-second project pitch
"I manually tested SauceDemo, a demo e-commerce store, end to end. I wrote a test plan, designed 73 test cases across login, catalogue, sorting, cart, checkout, session handling and negative testing, traced every requirement in an RTM, and wrote 8 defect reports. I used equivalence partitioning, boundary value analysis and a decision table for checkout validation, and I verified the money maths — item total, 8% tax and grand total — with dedicated calculation cases."

## Likely questions
**Q: Why SauceDemo?** It is a realistic store with seeded defect accounts (problem, visual, performance-glitch, error users), so I could practise honest defect reporting against known-bad behaviour without touching a production site.

**Q: How did you decide priority?** P1 = anything blocking revenue or security: valid/invalid login, add/remove cart, checkout validation and totals, order completion, logout/session protection. P2 = important but not blocking. P3 = cosmetic, edge and usability checks.

**Q: What is an RTM and why maintain one?** A Requirement Traceability Matrix maps each requirement to its test cases. It proves coverage, exposes untested requirements, and shows impact when a requirement changes. Mine traces 18 requirements to all 73 cases with no orphans.

**Q: Severity vs priority?** Severity is technical impact (a checkout-blocking bug is Critical); priority is fix urgency for the business. A typo on the home page can be low severity but high priority before a launch.

**Q: How do you write a good bug report?** Clear title, severity/priority, environment, exact steps to reproduce, expected vs actual, and evidence. In this pack I also label each defect's basis — seeded behaviour vs illustrative sample — so nothing is overstated.

**Q: Which design techniques did you use?** Equivalence partitioning for credential and form-input classes, boundary value analysis for cart size (0/1/6) and input length, a decision table for the three mandatory checkout fields, error guessing, and state-transition thinking for cart and session.

**Q: How did you test calculations?** Independent expected values: Backpack $29.99 + Bike Light $9.99 = $39.98 item total, 8% tax = $3.20, grand total $43.18 — each asserted in its own case so a failure points at the exact step.

**Q: What is regression testing here?** Re-running the P1 purchase flow after any change — login, sort, add to cart, checkout totals, finish, logout — to confirm nothing previously working broke.

**Q: What would you automate first?** The happy-path purchase and login validation: high repetition, stable locators, clear pass/fail. Visual and usability checks stay manual.

**Q: Entry and exit criteria?** Entry: app reachable, accounts working, cases reviewed, RTM complete. Exit: P1 cases passed or defects logged, no open Critical defects on the purchase flow, summary report published.

**Q: How do you handle a defect you cannot reproduce?** Re-check environment, data and steps; try the exact account and browser; add evidence and frequency; keep it open with notes rather than closing it silently.

**Q: Manual vs automation — when each?** Manual for exploratory, visual, usability and new-feature testing; automation for repetitive regression. This pack is deliberately automation-ready: stable IDs, steps and expected results convert directly into scripts.
