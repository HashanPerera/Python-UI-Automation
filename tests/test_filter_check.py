import playwright, pytest

def test_filter_items(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill("standard_user")
    page.locator("id=password").fill("secret_sauce")

    # Click the login button
    page.locator("id=login-button").click()

    # Verify that the user is logged in by checking for the presence of a specific element on the inventory page
    assert page.url == "https://www.saucedemo.com/inventory.html" and page.title() == "Swag Labs"

    # select the filter dropdown and choose "Price (low to high)"
    page.locator("//select").select_option("lohi")

    #verify 1st items on the list with applied filter
    product_name = page.locator("id=item_2_title_link").text_content()
    assert "Sauce Labs Onesie" == product_name
    print("Product name is: ", product_name)

    product_name = page.locator("id=item_5_title_link").text_content()
    assert "Sauce Labs Fleece Jacket" == product_name
    print("Product name is: ", product_name)
