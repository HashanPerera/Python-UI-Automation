#import playwright, pytest
from playwright.sync_api import Page, expect
from test_data.swag_labs_data import STANDARD_USER, INVALID_USER, EMPTY_USER

def test_login_happy_scenario(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill(STANDARD_USER["username"])
    page.locator("id=password").fill(STANDARD_USER["password"])

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that the user is logged in by checking for the presence of a specific element on the inventory page
    assert page.url.endswith("/inventory.html")
    assert page.title() == "Swag Labs"


def test_login_invalid_credentials(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")

    # Fill in invalid login credentials
    page.locator("id=user-name").fill(INVALID_USER["username"])
    page.locator("id=password").fill(INVALID_USER["password"])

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
    page.locator("id=user-name").fill(EMPTY_USER["username"])
    page.locator("id=password").fill(EMPTY_USER["password"])

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that an error message is displayed
    assert page.locator("//h3[@data-test='error']").text_content() == "Epic sadface: Username is required"

    