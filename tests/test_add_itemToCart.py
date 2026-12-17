import playwright, pytest

def test_add_item_to_cart(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill("standard_user")
    page.locator("id=password").fill("secret_sauce")

    # Click the login button
    page.locator("id=login-button").click()

    # Add an item to the cart
    page.locator("id=add-to-cart-sauce-labs-backpack").click()

    # Verify that the item is added to the cart by checking the cart badge count
    parent1 = page.locator("//a[@class='shopping_cart_link']")
    child1 = parent1.locator("//span[@class='shopping_cart_badge']")
    assert child1.text_content() == "1"

    # verify the cart page
    page.goto("https://www.saucedemo.com/cart.html")
    parent2 = page.locator("//div[@class='cart_item'][1]")
    child2 = parent2.locator("//div[@class='inventory_item_name']")
    assert child2.text_content() == "Sauce Labs Backpack"
