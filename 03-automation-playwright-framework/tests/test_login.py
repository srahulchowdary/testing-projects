import pytest
from playwright.sync_api import expect

from config import Config


@pytest.mark.smoke
def test_valid_login_reaches_products_page(login_page, page):
    login_page.login(Config.USERNAME, Config.PASSWORD)
    assert "inventory.html" in page.url
    assert page.locator(".title").inner_text() == "Products"


@pytest.mark.parametrize(
    "username,password,expected_error",
    [
        ("standard_user", "wrong_password", "Username and password do not match"),
        ("not_a_user", "secret_sauce", "Username and password do not match"),
        ("", "secret_sauce", "Username is required"),
        ("standard_user", "", "Password is required"),
    ],
    ids=["wrong-password", "unknown-user", "empty-username", "empty-password"],
)
def test_invalid_login_shows_error(login_page, page, username, password, expected_error):
    login_page.login(username, password)
    login_page.expect_error_contains(expected_error)
    assert "inventory.html" not in page.url


def test_locked_out_user_cannot_login(login_page, page):
    login_page.login(Config.LOCKED_USERNAME, Config.PASSWORD)
    login_page.expect_error_contains("Sorry, this user has been locked out")
    assert "inventory.html" not in page.url


@pytest.mark.smoke
def test_logout_returns_to_login_page(inventory_page, page):
    inventory_page.logout()
    expect(page.locator("#login-button")).to_be_visible()
    assert "inventory.html" not in page.url
