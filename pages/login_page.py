import playwright, pytest

def login_page(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill("standard_user")
    page.locator("id=password").fill("secret_sauce")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that the user is logged in by checking for the presence of a specific element on the inventory page
    assert page.url == "https://www.saucedemo.com/inventory.html" and page.title() == "Swag Labs"
    