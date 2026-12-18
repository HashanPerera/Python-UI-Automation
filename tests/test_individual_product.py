import playwright, pytest
from test_data.swag_labs_data import STANDARD_USER

def test_individual_product(page):
    # Navigate to the login page
    page.goto("https://www.saucedemo.com/")
    
    # Fill in credentials
    page.locator("id=user-name").fill(STANDARD_USER["username"])
    page.locator("id=password").fill(STANDARD_USER["password"])

    # Click the login button
    page.locator("id=login-button").click()

    #verify 1st items on the list - used parent and child locator to get the product name
    parent1 = page.locator("//div[@class='inventory_item'][1]")
    child1 = parent1.locator("//div[@class='inventory_item_name ']")
    product_name = child1.text_content()
    assert "Sauce Labs Backpack" == product_name

    #verify the product description of the 1st item on the list
    child2 = parent1.locator("//div[@class='inventory_item_desc']")
    assert "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection." == child2.text_content()
    
    #select 1st item on the list
    child1.click()
    
    #verify the product details page
    assert page.locator("//div[@class='inventory_details_name large_size']").text_content() == "Sauce Labs Backpack"
    assert page.locator("//div[@class='inventory_details_desc large_size']").text_content() == "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection."
    assert page.locator("//div[@class='inventory_details_price']").text_content() == "$29.99"
    
    
