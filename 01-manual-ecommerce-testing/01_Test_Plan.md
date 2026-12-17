# Test Plan — SauceDemo E-commerce (Manual Testing)

**Version:** 1.0 · **Author:** Rahul Chowdary Sureddi · **Application:** https://www.saucedemo.com

## 1. Objectives
- Verify the complete purchase journey works for a standard user: login → browse/sort → cart → checkout → confirmation → logout.
- Verify price, tax (8%) and total calculations are correct.
- Verify validation and error handling for invalid login and checkout input.
- Verify session security: protected pages cannot be opened without login, including after logout.
- Practise professional defect reporting using SauceDemo's seeded defect accounts.

## 2. Scope
### In scope
Login and account states (standard, locked-out, problem, performance-glitch, error, visual users); product listing, sorting and detail pages; cart add/remove/persistence/reset; checkout form validation, overview calculations, order completion and cancel paths; logout and session handling; UI layout, mobile viewport, cross-browser checks (Chrome, Firefox, mobile Safari/Chrome); keyboard usability.

### Out of scope
Payment-gateway processing (demo app has none); backend/API and database testing; load/stress testing; security penetration testing; the external Sauce Labs 'About' site beyond link navigation.

## 3. Test types
| Type | Focus in this project |
|---|---|
| Functional | Purchase flow, sorting, cart operations, calculations |
| Negative | Invalid/locked login, empty/invalid checkout fields, empty cart |
| Boundary | Add all 6 products, long input, whitespace/case handling |
| UI | Layout, images, masking, error banners, mobile viewport |
| Compatibility | Chrome, Firefox, mobile browsers, desktop/mobile widths |
| Security (basic) | Direct-URL access without session, back button after logout |
| Usability | Keyboard navigation, error-message clarity |
| Performance (basic) | performance_glitch_user login timing comparison |

## 4. Test approach
Black-box manual testing. Cases designed with equivalence partitioning (valid/invalid credential and form-input classes), boundary value analysis (cart size 0/1/6, long inputs) and a decision table for checkout mandatory-field combinations. Error guessing informed negative cases (empty cart checkout, duplicate add, special characters). Every requirement is traced in the RTM (`04_RTM.md`).

## 5. Test environment
- Browsers: Chrome (latest), Firefox (latest), iOS Safari / Android Chrome for mobile checks.
- Viewports: 1920×1080 desktop, 375×667 mobile.
- Test data: public demo accounts (password `secret_sauce`); catalogue prices as listed in TC-PROD-02; checkout data Rahul / Sureddi / 500070.

## 6. Entry criteria
- Application reachable and demo accounts working.
- Test plan, scenarios and cases reviewed; RTM complete.
- Browser/viewport matrix available.

## 7. Exit criteria
- All P1 cases executed and passed, or defects logged with severity/priority.
- No open Critical defects on the purchase flow.
- Test summary report published with metrics and residual risks.

## 8. Risks & mitigations
| Risk | Mitigation |
|---|---|
| Demo app behaviour changes without notice | Record date/environment on execution; re-verify seeded defects |
| Seeded defects mistaken for real regressions | Label defect basis clearly (seeded vs illustrative) |
| No real payment step | State scope limit; test overview maths thoroughly instead |
| Single tester, no device lab | Prioritise P1; use browser device emulation for mobile widths |

## 9. Deliverables
Test plan, scenarios, 73 test cases (Excel + CSV), RTM, 8 defect reports, test summary report, design-technique notes, interview talking points.
