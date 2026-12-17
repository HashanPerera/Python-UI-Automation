import playwright
import pytest
#from pages.login_page import login_page

""" @pytest.fixture
def login_page(page):
    return page.goto("https://www.saucedemo.com/") """

def test_login_happy_scenario(page):
    """ # login to login page
    login_page(page) """
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill("standard_user")
    page.locator("id=password").fill("secret_sauce")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that the user is logged in by checking for the presence of a specific element on the inventory page
    assert page.url.endswith("/inventory.html")
    assert page.title() == "Swag Labs"


def test_login_invalid_credentials(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")

    # Fill in invalid login credentials
    page.locator("id=user-name").fill("invalid_user")
    page.locator("id=password").fill("invalid_password")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that an error message is displayed
    # error_message = page.locator("data-test=error").text_content()
    # assert "Username and password do not match any user in this service" in error_message
    assert page.locator("//h3[@data-test='error']").text_content() == "Epic sadface: Username and password do not match any user in this service"

def test_login_empty_credentials(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in empty login credentials
    page.locator("id=user-name").fill("")
    page.locator("id=password").fill("")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that an error message is displayed
    assert page.locator("//h3[@data-test='error']").text_content() == "Epic sadface: Username is required"

    