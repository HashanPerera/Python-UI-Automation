import playwright, pytest

def test_remove_item_from_cart(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill("standard_user")
    page.locator("id=password").fill("secret_sauce")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that the user is logged in by checking for the presence of a specific element on the inventory page
    assert page.url == "https://www.saucedemo.com/inventory.html" and page.title() == "Swag Labs"
    
    # Add an item to the cart
    page.locator("id=add-to-cart-sauce-labs-backpack").click()

    # Verify that the item is added to the cart by checking the cart badge count
    parent = page.locator("//a[@class='shopping_cart_link']")
    child = parent.locator("//span[@class='shopping_cart_badge']")
    assert child.text_content() == "1"

    # verify the cart page"
    page.locator("//a[@class='shopping_cart_link']").click()
    assert page.url.endswith("/cart.html")

    #click the remove button to remove the item from the cart
    page.locator("id=remove-sauce-labs-backpack").click()

    # verify that the item is removed from the cart by checking the cart badge count
    parent = page.locator("//a[@class='shopping_cart_link']")
    child = parent.locator("//span[@class='shopping_cart_badge']")
    assert child.count() == 0 and page.locator("//div[@class='cart_item']").count() == 0