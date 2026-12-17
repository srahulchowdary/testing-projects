# Interview Q&A — Automation Testing Concepts

Answers are written the way I'd explain them in an interview, with references to
where each concept is used in this framework.

## 1. What is the Page Object Model (POM), and why use it?
POM means each screen of the application gets one class that owns its locators
and the actions a user can perform there (`LoginPage`, `InventoryPage`,
`CartPage`, `CheckoutPage` in `pages/`). Tests then read like user journeys —
`inventory_page.add_to_cart(BACKPACK)` — instead of raw selector soup. If a
locator changes, I fix it in exactly one place instead of in every test. That
is the difference between a maintainable framework and a pile of scripts.

## 2. Why Playwright over Selenium?
Playwright auto-waits for elements to be visible, stable and enabled before
acting, which removes most `sleep()` calls and flakiness. It also gives
isolated browser contexts (like incognito windows) cheaply, built-in tracing
and screenshots, and one API for Chromium/Firefox/WebKit. Selenium is still
widely used, but needs explicit waits and more boilerplate for the same result.

## 3. What are pytest fixtures, and how are they used here?
Fixtures are reusable setup/teardown units that tests request by name.
In `conftest.py`: `browser` is session-scoped (launch once, fast), `page`
gives every test a fresh browser context (isolation), and `inventory_page`
builds on `page` to hand tests a page that is already logged in. A test that
needs a logged-in user just declares `inventory_page` as a parameter —
pytest wires the rest. Scope choice is a speed/isolation trade-off I can
explain and defend.

## 4. How do you handle waits? What makes tests flaky?
Never `time.sleep()`. Playwright's auto-waiting plus web-first assertions
(`expect(locator).to_be_visible()`, `to_have_text(...)`) retry until a
timeout, so tests proceed as soon as the app is ready and fail with a clear
message if it never gets there. Common flakiness causes: fixed sleeps,
shared state between tests, brittle selectors (long XPath, CSS classes that
change), test-order dependence, and animations. This framework counters each:
auto-waits, fresh context per test, stable `id`/`data-test` locators, and
independent tests that set up their own data.

## 5. Which locators do you prefer, and why?
In order: `data-test`/test-id attributes (built for testing, immune to styling
changes), then `id`, then role/text-based locators, then CSS. XPath is a last
resort because it breaks when the DOM structure changes. SauceDemo exposes
`data-test` attributes, so add/remove buttons are located by product slug,
e.g. `[data-test="add-to-cart-sauce-labs-backpack"]`.

## 6. How does data-driven / parametrized testing help?
`@pytest.mark.parametrize` runs one test body against many data rows — here:
4 invalid-login combinations, 4 sort orders, 3 checkout validation cases.
Each row is reported as its own test, so a failure tells you exactly which
case broke. It keeps coverage high without copy-pasting test code.

## 7. How is configuration managed?
`config.py` reads environment variables (`BASE_URL`, `SAUCE_USERNAME`,
`HEADLESS`, `BROWSER`) with demo defaults. The same suite runs locally headed
for debugging, headless in CI, or against a staging URL — no code edits, and
real credentials never live in the repo.

## 8. What happens when a test fails?
A hook in `conftest.py` captures a full-page screenshot to
`reports/screenshots/`, and pytest-html produces a self-contained
`reports/report.html` plus `reports/junit.xml` for CI dashboards. First
triage step is always: read the assertion, look at the screenshot, then
decide whether it's a product bug, a test bug, or an environment issue.

## 9. How does CI work for this project?
`.github/workflows/tests.yml` runs on every push/PR: checkout, Python 3.12,
install dependencies, `playwright install --with-deps chromium`, run pytest
headless, and upload the HTML report/screenshots as build artifacts even when
tests fail (`if: always()`). Smoke tests can be run alone with
`pytest -m smoke` for a fast gate; the full suite is the regression pack.

## 10. What would you automate vs. test manually?
Automate stable, repetitive, high-value flows: login, sorting, cart maths,
checkout, validation — exactly this suite. Keep exploratory testing, usability
judgement, and one-off checks manual. Automating everything is a trap;
automating the regression-critical paths and running them on every commit is
where the return on investment is.

## 11. How do you verify sorting and totals rather than just "page loaded"?
Assertions check real behaviour: product names/prices are read from the page
and compared against a sorted copy of themselves, and checkout asserts the
exact total ($43.18 = $39.98 items + 8% tax). A test that only checks "no
error shown" proves almost nothing.

## 12. How would you scale this framework?
Add API tests for setup/teardown (create state via API, verify via UI),
parallel execution with pytest-xdist, cross-browser runs via the `BROWSER`
env var, Allure reporting, and visual-regression snapshots. The POM structure
means new pages are new classes, not rewrites.
