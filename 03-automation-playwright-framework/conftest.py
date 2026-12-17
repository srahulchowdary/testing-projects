"""Shared fixtures.

Design choices worth explaining in an interview:
- One browser per test session (fast), but a FRESH browser context per test
  (isolated cookies/local storage, so tests cannot leak state into each other).
- `logged_in_page` builds on `page`, so tests declare what they need and
  pytest wires the setup/teardown automatically (dependency injection).
- On failure, a screenshot is attached to the HTML report and saved to
  reports/screenshots/ — the first thing you want when triaging a red build.
"""
import os
from datetime import datetime

import pytest
from playwright.sync_api import sync_playwright

from config import Config, proxy_settings
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(scope="session")
def browser():
    with sync_playwright() as playwright:
        browser_type = getattr(playwright, Config.BROWSER)
        launch_kwargs = {"headless": Config.HEADLESS}
        if Config.EXECUTABLE_PATH:
            launch_kwargs["executable_path"] = Config.EXECUTABLE_PATH
        browser = browser_type.launch(**launch_kwargs)
        yield browser
        browser.close()


@pytest.fixture()
def page(browser):
    context = browser.new_context(proxy=proxy_settings())
    context.set_default_timeout(Config.DEFAULT_TIMEOUT_MS)
    page = context.new_page()
    yield page
    context.close()


@pytest.fixture()
def login_page(page) -> LoginPage:
    login = LoginPage(page, Config.BASE_URL)
    login.open()
    return login


@pytest.fixture()
def inventory_page(page) -> InventoryPage:
    """A page already logged in as the standard user, on the Products page."""
    login = LoginPage(page, Config.BASE_URL)
    login.open()
    login.login(Config.USERNAME, Config.PASSWORD)
    inventory = InventoryPage(page, Config.BASE_URL)
    inventory.expect_loaded()
    return inventory


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page is None:
            # Page-object fixtures wrap the same underlying page.
            for fixture_name in ("inventory_page", "login_page"):
                obj = item.funcargs.get(fixture_name)
                if obj is not None:
                    page = obj.page
                    break
        if page is not None:
            os.makedirs("reports/screenshots", exist_ok=True)
            stamp = datetime.now().strftime("%Y%m%d-%H%M%S")
            path = f"reports/screenshots/{item.name}-{stamp}.png"
            try:
                page.screenshot(path=path, full_page=True)
                print(f"\nFailure screenshot saved: {path}")
            except Exception as exc:  # never mask the real test failure
                print(f"\nCould not capture failure screenshot: {exc}")
