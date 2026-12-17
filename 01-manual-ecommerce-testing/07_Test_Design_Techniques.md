# Test Design Techniques Used in This Project

## 1. Equivalence Partitioning (EP)
Inputs are divided into classes that should behave the same way, and one representative per class is tested.
- **Login credentials:** valid user (TC-LOGIN-01), locked user (TC-LOGIN-03), wrong password (TC-LOGIN-04), unknown user (TC-LOGIN-05), empty fields (TC-LOGIN-06 to 08).
- **Checkout fields:** all valid (TC-CHK-06), each field empty in turn (TC-CHK-02 to 04), all empty (TC-CHK-05).

## 2. Boundary Value Analysis (BVA)
Defects cluster at edges, so boundaries are tested explicitly.
- **Cart size:** 0 items (TC-CART-07), 1 item (TC-CART-01), all 6 items — the maximum (TC-CART-03).
- **Input length:** empty, normal, and 200-character checkout input (TC-CHK-08).
- **Price sorting ties:** the two $15.99 products test stable ordering at an equal-value boundary (TC-PROD-07).

## 3. Decision Table — Checkout Mandatory Fields
Three mandatory fields give 2³ = 8 combinations; the table shows which error must appear first.

| # | First Name | Last Name | Postal Code | Expected outcome | Case |
|---|---|---|---|---|---|
| 1 | ✓ | ✓ | ✓ | Proceed to overview | TC-CHK-06 |
| 2 | ✗ | ✓ | ✓ | First Name required | TC-CHK-02 |
| 3 | ✓ | ✗ | ✓ | Last Name required | TC-CHK-03 |
| 4 | ✓ | ✓ | ✗ | Postal Code required | TC-CHK-04 |
| 5 | ✗ | ✗ | ✗ | First Name required (first error wins) | TC-CHK-05 |
| 6 | ✗ | ✗ | ✓ | First Name required | Covered by rule order |
| 7 | ✗ | ✓ | ✗ | First Name required | Covered by rule order |
| 8 | ✓ | ✗ | ✗ | Last Name required | Covered by rule order |

## 4. Error Guessing
Experience-based negative cases: duplicate add-to-cart (TC-CART-12), checkout with empty cart (TC-CART-07), special characters in names (TC-CHK-07), back button after logout (TC-SESS-02), direct URL access without a session (TC-SESS-03/04).

## 5. State Transition (cart & session)
Cart states empty → 1 item → many items → reset/cleared after order (TC-CART-01/03/11, TC-CHK-15); session states logged-out → logged-in → logged-out with protected-page checks at each transition (TC-SESS-01 to 05).
