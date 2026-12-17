from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class CheckoutPage(BasePage):
    """Covers checkout step one (information), step two (overview) and complete."""

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.first_name = page.locator("#first-name")
        self.last_name = page.locator("#last-name")
        self.postal_code = page.locator("#postal-code")
        self.continue_button = page.locator("#continue")
        self.finish_button = page.locator("#finish")
        self.error_message = page.locator('[data-test="error"]')
        self.total_label = page.locator(".summary_total_label")
        self.complete_header = page.locator(".complete-header")

    def fill_information(self, first: str, last: str, postal: str):
        self.first_name.fill(first)
        self.last_name.fill(last)
        self.postal_code.fill(postal)

    def continue_to_overview(self):
        self.continue_button.click()

    def expect_error_contains(self, text: str):
        expect(self.error_message).to_be_visible()
        expect(self.error_message).to_contain_text(text)

    def finish_order(self):
        self.finish_button.click()

    def expect_order_complete(self):
        expect(self.complete_header).to_have_text("Thank you for your order!")
