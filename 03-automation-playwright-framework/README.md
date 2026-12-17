# Automation Testing Framework — Python + Playwright + pytest

A UI test-automation framework for [SauceDemo](https://www.saucedemo.com)
(Swag Labs demo store), built to professional standards: **Page Object Model**,
data-driven tests, isolated browser contexts, screenshot-on-failure,
HTML/JUnit reporting, environment-based configuration and a GitHub Actions
CI pipeline.

**Author:** Rahul Chowdary Sureddi · **Stack:** Python 3.12 · Playwright · pytest · pytest-html

## Why this project
Manual testing proves you can find bugs; automation proves you can stop them
coming back. This framework automates the regression-critical journeys of an
e-commerce store — login, product sorting, cart operations and checkout —
exactly the flows that must work on every release.

## Framework architecture

```mermaid
flowchart TD
    subgraph Tests["tests/ — what to verify"]
        T1[test_login.py]
        T2[test_inventory.py]
        T3[test_cart.py]
        T4[test_checkout.py]
    end
    subgraph Pages["pages/ — Page Object Model"]
        P1[LoginPage]
        P2[InventoryPage]
        P3[CartPage]
        P4[CheckoutPage]
        P0[BasePage]
    end
    subgraph Support["Support"]
        C[conftest.py<br/>fixtures + screenshot on failure]
        CFG[config.py<br/>env-based configuration]
        D[utils/test_data.py]
    end
    Tests --> Pages
    Pages --> P0
    Tests --> C
    C --> CFG
    Tests --> D
    C --> R[reports/<br/>report.html · junit.xml · screenshots/]
```

Design decisions:
- **Page Object Model** — locators and page actions live in one class per
  screen; tests read like user journeys and a UI change is fixed in one place.
- **Fresh browser context per test** — full isolation (cookies/storage),
  while the browser itself is launched once per session for speed.
- **No `sleep()` anywhere** — Playwright auto-waiting and web-first
  assertions (`expect(...).to_have_text(...)`) eliminate the main source of
  flaky UI tests.
- **Stable locators** — `id` and `data-test` attributes first, never brittle
  XPath.
- **Configuration via environment variables** — same suite locally, in CI,
  or against staging, with no code changes and no secrets in the repo.
- **Screenshot on failure** — captured automatically to
  `reports/screenshots/` for fast triage.

## Test coverage (20 tests)

| Area | Tests | What is verified |
|---|---|---|
| Login | 7 | Valid login; wrong password, unknown user, empty username, empty password (parametrized); locked-out user; logout |
| Inventory | 5 | 6 unique products listed; sort by name A→Z and Z→A; sort by price low→high and high→low |
| Cart | 4 | Add single item (badge = 1); add 3 items (badge = 3); remove from inventory page; remove from cart page |
| Checkout | 4 | End-to-end happy path incl. exact total **$43.18** (items + 8% tax) and cart cleared; validation errors for missing first name / last name / postal code (parametrized) |

Smoke tests (login, logout, add-to-cart, checkout) are marked
`@pytest.mark.smoke` for a fast commit gate: `pytest -m smoke`.

## How to run

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install chromium

pytest                 # full suite, headless, with HTML + JUnit reports
pytest -m smoke        # critical-path tests only
HEADLESS=false pytest  # watch the browser while debugging
```

Optional environment variables: `BASE_URL`, `SAUCE_USERNAME`,
`SAUCE_PASSWORD`, `BROWSER` (`chromium`/`firefox`/`webkit`), `HEADLESS`,
`EXECUTABLE_PATH` (use a system Chrome/Chromium binary instead of the
Playwright download). An `HTTPS_PROXY` in the environment is honoured
automatically for corporate/CI networks.
Defaults target the public SauceDemo demo account (`standard_user`).

Reports are written to `reports/report.html` (self-contained, shareable)
and `reports/junit.xml` (for CI dashboards).

## CI/CD
`.github/workflows/tests.yml` runs the full suite headless on every push and
pull request to `main`, and uploads the HTML report, JUnit results and any
failure screenshots as build artifacts.

## Latest run results
**20 passed, 0 failed** (full suite, ~10 seconds, headless Chromium,
17 December 2026). Smoke subset: **4 passed** (`pytest -m smoke`).
Evidence from the real run is saved in `reports/` — `report.html`,
`junit.xml` and `test-output.txt`.

> Environment note: the sandbox this was built in blocks direct browser
> access to saucedemo.com (proxy tunnel failure), so the verification run
> used the framework's `BASE_URL` override against a locally served mirror
> of the same SauceDemo application. The default configuration and the CI
> workflow target the live https://www.saucedemo.com, and no test code
> changes are needed to run there.
>
> The screenshot-on-failure hook was also verified for real during
> development: an early logout assertion raced the page transition, failed,
> and produced a screenshot in `reports/screenshots/` — fixed by replacing
> an instant `is_visible()` check with a retrying web-first assertion,
> which is exactly the anti-flakiness practice described above.

## Interview talking points
See [INTERVIEW_QA.md](INTERVIEW_QA.md) for detailed answers on POM, fixtures,
waits/flakiness, locator strategy, parametrization, reporting and CI — each
tied to a concrete choice in this codebase.

## Project structure
```
03-automation-playwright-framework/
├── config.py                  # env-based configuration
├── conftest.py                # fixtures + screenshot-on-failure hook
├── pytest.ini                 # markers + report options
├── requirements.txt
├── pages/                     # Page Object Model
│   ├── base_page.py
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── test_login.py
│   ├── test_inventory.py
│   ├── test_cart.py
│   └── test_checkout.py
├── utils/test_data.py
├── reports/                   # generated: report.html, junit.xml, screenshots/
└── .github/workflows/tests.yml
```
