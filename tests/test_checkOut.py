import playwright, pytest
from test_data.swag_labs_data import STANDARD_USER

def test_checkout(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill(STANDARD_USER["username"])
    page.locator("id=password").fill(STANDARD_USER["password"])

    # Click the login button
    page.locator("id=login-button").click()

    # Add an item to the cart
    page.locator("id=add-to-cart-sauce-labs-backpack").click()

    # go to the checkout page through the cart page
    page.goto("https://www.saucedemo.com/cart.html")
    page.locator("id=checkout").click()

    # Fill in checkout information
    page.locator("id=first-name").fill("John")
    page.locator("id=last-name").fill("Doe")
    page.locator("id=postal-code").fill("12345")
    page.locator("id=continue").click()

    #verify that the user is on the checkout overview page
    assert page.url.endswith("/checkout-step-two.html")
    assert page.locator("//div[@class='summary_total_label']").text_content() == "Total: $32.39"
    
    page.locator("id=finish").click()
    assert page.url.endswith("/checkout-complete.html") and page.locator("//h2[@class='complete-header']").text_content() == "Thank you for your order!"