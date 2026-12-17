import playwright
import pytest

""" @pytest.fixture
def login_page(page):
    return page.goto("https://example.com/login") """

def test_login_check(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")

    # Fill in the login credentials
    page.locator("id=user-name").fill("standard_user")
    page.locator("id=password").fill("secret_sauce")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that the user is redirected to the inventory page
    assert page.url == "https://www.saucedemo.com/inventory.html" and page.title() == "Swag Labs"