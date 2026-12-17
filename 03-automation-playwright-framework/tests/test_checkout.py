import pytest

from config import Config
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.test_data import BACKPACK, BIKE_LIGHT


def _go_to_checkout(inventory_page, page) -> CheckoutPage:
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.go_to_cart()
    CartPage(page, Config.BASE_URL).checkout()
    return CheckoutPage(page, Config.BASE_URL)


@pytest.mark.smoke
def test_checkout_happy_path_end_to_end(inventory_page, page):
    checkout = _go_to_checkout(inventory_page, page)
    checkout.fill_information("Rahul", "Sureddi", "500070")
    checkout.continue_to_overview()

    assert "checkout-step-two.html" in page.url
    # Backpack $29.99 + Bike Light $9.99 = $39.98, tax 8% = $3.20, total $43.18
    assert checkout.total_label.inner_text() == "Total: $43.18"

    checkout.finish_order()
    checkout.expect_order_complete()
    assert "checkout-complete.html" in page.url
    assert inventory_page.cart_count() == 0  # cart cleared after ordering


@pytest.mark.parametrize(
    "first,last,postal,expected_error",
    [
        ("", "Sureddi", "500070", "First Name is required"),
        ("Rahul", "", "500070", "Last Name is required"),
        ("Rahul", "Sureddi", "", "Postal Code is required"),
    ],
    ids=["missing-first-name", "missing-last-name", "missing-postal-code"],
)
def test_checkout_validation_errors(inventory_page, page, first, last, postal, expected_error):
    checkout = _go_to_checkout(inventory_page, page)
    checkout.fill_information(first, last, postal)
    checkout.continue_to_overview()
    checkout.expect_error_contains(expected_error)
    assert "checkout-step-one.html" in page.url  # stayed on the form
