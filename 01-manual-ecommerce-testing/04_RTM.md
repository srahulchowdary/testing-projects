# Requirement Traceability Matrix (RTM)

Every requirement maps to at least one test case; every test case maps back to a requirement. Coverage: 18 requirements, 73 test cases, no orphan requirements.

| Req ID | Requirement | Module | Test cases | Status |
|---|---|---|---|---|
| REQ-01 | Registered user can log in with valid credentials | Login | TC-LOGIN-01, TC-LOGIN-02 | Designed — Not Run |
| REQ-02 | Locked-out and invalid users are rejected with clear errors | Login | TC-LOGIN-03 to TC-LOGIN-08 | Designed — Not Run |
| REQ-03 | Login input is handled safely (masking, whitespace, case) | Login | TC-LOGIN-09 to TC-LOGIN-12 | Designed — Not Run |
| REQ-04 | Catalogue lists all products with correct prices and images | Product Listing | TC-PROD-01, TC-PROD-02, TC-PROD-11 | Designed — Not Run |
| REQ-05 | Products can be sorted by name and price, both directions | Sorting | TC-PROD-03 to TC-PROD-07 | Designed — Not Run |
| REQ-06 | Product detail page matches listing and supports add to cart | Product Details | TC-PROD-08 to TC-PROD-10 | Designed — Not Run |
| REQ-07 | Layout works on desktop and mobile widths; menu is complete | UI / Menu | TC-PROD-12 to TC-PROD-14 | Designed — Not Run |
| REQ-08 | Items can be added to and removed from the cart with badge updates | Cart | TC-CART-01 to TC-CART-06, TC-CART-12 | Designed — Not Run |
| REQ-09 | Cart persists across refresh and can be reset | Cart | TC-CART-09 to TC-CART-11 | Designed — Not Run |
| REQ-10 | Empty-cart and continue-shopping behaviour is safe | Cart | TC-CART-07, TC-CART-08 | Designed — Not Run |
| REQ-11 | Checkout form validates mandatory fields | Checkout | TC-CHK-01 to TC-CHK-08 | Designed — Not Run |
| REQ-12 | Overview item total, 8% tax and grand total are correct | Checkout | TC-CHK-09 to TC-CHK-13 | Designed — Not Run |
| REQ-13 | Order can be completed, confirmed and cart cleared | Checkout | TC-CHK-14, TC-CHK-15 | Designed — Not Run |
| REQ-14 | Checkout can be cancelled safely from both steps | Checkout | TC-CHK-16, TC-CHK-17 | Designed — Not Run |
| REQ-15 | Logout ends the session and protected pages stay protected | Session | TC-SESS-01 to TC-SESS-08 | Designed — Not Run |
| REQ-16 | Seeded defect accounts behave as documented and defects are logged | Negative | TC-NEG-01 to TC-NEG-05 | Designed — Not Run |
| REQ-17 | Purchase flow works across browsers and mobile | Compatibility | TC-NEG-06 to TC-NEG-08 | Designed — Not Run |
| REQ-18 | App is usable by keyboard and errors are understandable | Usability | TC-NEG-09, TC-NEG-10 | Designed — Not Run |
