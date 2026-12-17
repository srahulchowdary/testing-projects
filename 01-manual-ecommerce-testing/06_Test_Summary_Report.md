# Test Summary Report — SauceDemo E-commerce (Manual Testing)

**Status:** Test design complete — **ready to execute**. No execution results are claimed in this pack; all 73 cases are **Not Run** until executed and evidenced.

## Coverage metrics
### Test cases by module
| Module | Cases |
|---|---|
| Login | 12 |
| Product Listing & Sorting | 14 |
| Cart | 12 |
| Checkout | 17 |
| Logout & Session | 8 |
| Negative, Compatibility & Usability | 10 |
| **Total** | **73** |

### Test cases by priority
| Priority | Cases |
|---|---|
| P1 | 33 |
| P2 | 23 |
| P3 | 17 |

### Test cases by type
| Type | Cases |
|---|---|
| Functional | 37 |
| Negative | 16 |
| UI | 5 |
| Boundary | 4 |
| Compatibility | 4 |
| Security | 3 |
| Usability | 2 |
| UI / Security | 1 |
| Performance | 1 |

![Test cases by module](assets/cases_by_module.png)

![Defects by severity](assets/defects_by_severity.png)

## Defect summary
8 defect reports raised at design stage (2 Critical, 3 Major, 3 Minor).
Five are based on SauceDemo's seeded defect accounts and three are labelled illustrative samples; all require confirmation during execution before being treated as observed defects.

## Execution summary (to complete on execution)
| Result | Count |
|---|---|
| Passed | — |
| Failed | — |
| Blocked | — |
| Not Run | 73 |

## Readiness assessment
- Requirements traced: 18/18 in the RTM, no orphan requirements.
- P1 coverage concentrates on the purchase flow, checkout maths and session security — the highest-risk areas.
- Entry criteria met for execution; exit criteria (see Test Plan) apply once execution begins.

## Residual risks
Demo-app changes may alter seeded behaviour; no real payment step exists to test; mobile coverage relies on emulation plus one real-device pass.
