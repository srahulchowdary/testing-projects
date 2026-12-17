# Bug Reports — SauceDemo E-commerce

Basis labels keep this pack honest: **seeded** defects are SauceDemo's documented problem/visual/performance/error account behaviours, to confirm on execution; **illustrative** defects are realistic sample reports for common e-commerce issues, to verify during execution. No screenshots or execution evidence are fabricated.

## BUG-01 — problem_user: all product images show the same (incorrect) image

- **Severity:** Major · **Priority:** P2 · **Status:** New (to confirm on execution)
- **Basis:** Known seeded behaviour of SauceDemo's problem_user account — to confirm on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Login as problem_user / secret_sauce; 2. View the Products page; 3. Compare each product image with its name
- **Expected result:** Each product shows its own correct image
- **Actual result:** Product images are identical/incorrect and do not match the products

## BUG-02 — problem_user: some Add to cart buttons do not add the item

- **Severity:** Critical · **Priority:** P1 · **Status:** New (to confirm on execution)
- **Basis:** Known seeded behaviour of SauceDemo's problem_user account — to confirm on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Login as problem_user; 2. Click Add to cart on each product in turn; 3. Check the cart badge after each click
- **Expected result:** Every click adds the item and increments the badge
- **Actual result:** For some products the click has no effect and the badge does not change

## BUG-03 — problem_user: checkout last-name field does not accept input correctly

- **Severity:** Critical · **Priority:** P1 · **Status:** New (to confirm on execution)
- **Basis:** Known seeded behaviour of SauceDemo's problem_user account — to confirm on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Login as problem_user; 2. Add an item and go to checkout; 3. Type a last name
- **Expected result:** Last name is entered as typed and checkout can continue
- **Actual result:** Last-name input behaves incorrectly, blocking checkout completion

## BUG-04 — visual_user: header/cart layout is misaligned

- **Severity:** Minor · **Priority:** P3 · **Status:** New (to confirm on execution)
- **Basis:** Known seeded behaviour of SauceDemo's visual_user account — to confirm on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Login as visual_user / secret_sauce; 2. Inspect header, cart icon and product grid alignment
- **Expected result:** Header elements are aligned as for standard_user
- **Actual result:** Elements are offset/misaligned compared with the standard layout

## BUG-05 — performance_glitch_user: login takes several seconds

- **Severity:** Major · **Priority:** P2 · **Status:** New (to confirm on execution)
- **Basis:** Known seeded behaviour of SauceDemo's performance_glitch_user account — to time on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Login as performance_glitch_user; 2. Measure time until Products page is usable; 3. Compare with standard_user
- **Expected result:** Login completes within ~2 seconds like standard_user
- **Actual result:** Login is delayed by several seconds with no loading indicator

## BUG-06 — Checkout allows order completion flow to start with an empty cart

- **Severity:** Major · **Priority:** P2 · **Status:** New (to confirm on execution)
- **Basis:** Illustrative sample defect (common e-commerce issue) — verify against TC-CART-07 on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Login; 2. Open cart with no items; 3. Click Checkout
- **Expected result:** Checkout is disabled or blocked with a 'cart is empty' message
- **Actual result:** Checkout form opens with no items, allowing a meaningless order flow

## BUG-07 — Name fields accept numbers and special characters without validation

- **Severity:** Minor · **Priority:** P3 · **Status:** New (to confirm on execution)
- **Basis:** Illustrative sample defect — verify against TC-CHK-07 on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Go to checkout; 2. Enter 'Rahul123' and 'Sureddi@#'; 3. Click Continue
- **Expected result:** Validation error for invalid name characters
- **Actual result:** Input is accepted and checkout proceeds

## BUG-08 — No order confirmation number is shown after successful checkout

- **Severity:** Minor · **Priority:** P3 · **Status:** New (to confirm on execution)
- **Basis:** Illustrative sample defect (usability) — verify against TC-CHK-14 on execution
- **Environment:** saucedemo.com, Chrome latest, desktop viewport (re-verify on execution)
- **Steps to reproduce:** 1. Complete a purchase; 2. Read the confirmation page
- **Expected result:** Confirmation includes an order/reference number for support queries
- **Actual result:** Only a thank-you message is shown, with no order reference
