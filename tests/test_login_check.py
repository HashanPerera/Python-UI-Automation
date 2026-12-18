#import playwright, pytest
from playwright.sync_api import Page, expect
from test_data.swag_labs_data import STANDARD_USER, INVALID_USER, EMPTY_USER
from pages.login_page import LoginPage

def test_login_happy_scenario(page):
    # login with standard user credentials
    login = LoginPage(page)
    login.login_with_standard_user()

    # Verify that the user is logged in by checking for the presence of a specific element on the inventory page
    assert page.url.endswith("/inventory.html")
    assert page.title() == "Swag Labs"

def test_login_invalid_credentials(page):
    # login with invalid user credentials
    login = LoginPage(page)
    login.login_with_invalid_user()

    # Verify that an error message is displayed
    assert page.locator("//h3[@data-test='error']").text_content() == "Epic sadface: Username and password do not match any user in this service"

def test_login_empty_credentials(page):
    # login with empty user credentials
    login = LoginPage(page)
    login.login_with_empty_user()

    # Verify that an error message is displayed
    assert page.locator("//h3[@data-test='error']").text_content() == "Epic sadface: Username is required"
 