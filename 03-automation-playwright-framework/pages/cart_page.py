from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.title = page.locator(".title")
        self.cart_items = page.locator(".cart_item")
        self.item_names = page.locator(".inventory_item_name")
        self.checkout_button = page.locator("#checkout")
        self.continue_shopping_button = page.locator("#continue-shopping")

    def expect_loaded(self):
        expect(self.title).to_have_text("Your Cart")

    def item_count(self) -> int:
        return self.cart_items.count()

    def remove_item(self, product_slug: str):
        self.page.locator(f'[data-test="remove-{product_slug}"]').click()

    def checkout(self):
        self.checkout_button.click()
