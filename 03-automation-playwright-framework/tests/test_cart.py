import pytest

from pages.cart_page import CartPage
from config import Config
from utils.test_data import BACKPACK, BIKE_LIGHT, FLEECE_JACKET


@pytest.mark.smoke
def test_add_single_item_updates_cart_badge(inventory_page):
    assert inventory_page.cart_count() == 0
    inventory_page.add_to_cart(BACKPACK)
    assert inventory_page.cart_count() == 1


def test_add_multiple_items_updates_cart_badge(inventory_page):
    for slug in (BACKPACK, BIKE_LIGHT, FLEECE_JACKET):
        inventory_page.add_to_cart(slug)
    assert inventory_page.cart_count() == 3


def test_remove_item_from_inventory_page(inventory_page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.remove_from_cart(BACKPACK)
    assert inventory_page.cart_count() == 1


def test_remove_item_from_cart_page(inventory_page, page):
    inventory_page.add_to_cart(BACKPACK)
    inventory_page.add_to_cart(BIKE_LIGHT)
    inventory_page.go_to_cart()

    cart = CartPage(page, Config.BASE_URL)
    cart.expect_loaded()
    assert cart.item_count() == 2

    cart.remove_item(BACKPACK)
    assert cart.item_count() == 1
    assert inventory_page.cart_count() == 1
