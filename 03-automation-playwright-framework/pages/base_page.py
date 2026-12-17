import re

from playwright.sync_api import Page, expect


class BasePage:
    """Shared behaviour for every page object: navigation and waits.

    Playwright auto-waits for elements to be actionable, so page objects
    never use time.sleep() — that is the single biggest cause of flaky UI tests.
    """

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")

    def open(self, path: str = ""):
        self.page.goto(f"{self.base_url}/{path.lstrip('/')}")
        return self

    def expect_url_contains(self, fragment: str):
        expect(self.page).to_have_url(re.compile(re.escape(fragment)))
