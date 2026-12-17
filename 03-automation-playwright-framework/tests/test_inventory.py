import pytest


def test_inventory_lists_six_products(inventory_page):
    assert inventory_page.items.count() == 6
    assert len(set(inventory_page.product_names())) == 6  # all names unique


@pytest.mark.parametrize(
    "sort_value,reverse",
    [("az", False), ("za", True)],
    ids=["name-a-to-z", "name-z-to-a"],
)
def test_sort_products_by_name(inventory_page, sort_value, reverse):
    inventory_page.sort_by(sort_value)
    names = inventory_page.product_names()
    assert names == sorted(names, reverse=reverse)


@pytest.mark.parametrize(
    "sort_value,reverse",
    [("lohi", False), ("hilo", True)],
    ids=["price-low-to-high", "price-high-to-low"],
)
def test_sort_products_by_price(inventory_page, sort_value, reverse):
    inventory_page.sort_by(sort_value)
    prices = inventory_page.product_prices()
    assert prices == sorted(prices, reverse=reverse)
