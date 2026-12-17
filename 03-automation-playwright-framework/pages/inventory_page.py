from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Product listing page shown after login (/inventory.html)."""

    def __init__(self, page: Page, base_url: str):
        super().__init__(page, base_url)
        self.title = page.locator(".title")
        self.items = page.locator(".inventory_item")
        self.item_names = page.locator(".inventory_item_name")
        self.item_prices = page.locator(".inventory_item_price")
        self.sort_dropdown = page.locator(".product_sort_container")
        self.cart_link = page.locator(".shopping_cart_link")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.menu_button = page.locator("#react-burger-menu-btn")
        self.logout_link = page.locator("#logout_sidebar_link")

    def expect_loaded(self):
        expect(self.title).to_have_text("Products")
        expect(self.items.first).to_be_visible()

    def product_names(self) -> list[str]:
        return self.item_names.all_inner_texts()

    def product_prices(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.item_prices.all_inner_texts()]

    def sort_by(self, value: str):
        """value: az | za | lohi | hilo"""
        self.sort_dropdown.select_option(value)

    def add_to_cart(self, product_slug: str):
        self.page.locator(f'[data-test="add-to-cart-{product_slug}"]').click()

    def remove_from_cart(self, product_slug: str):
        self.page.locator(f'[data-test="remove-{product_slug}"]').click()

    def cart_count(self) -> int:
        if self.cart_badge.count() == 0:
            return 0
        return int(self.cart_badge.inner_text())

    def go_to_cart(self):
        self.cart_link.click()

    def logout(self):
        self.menu_button.click()
        expect(self.logout_link).to_be_visible()
        self.logout_link.click()
