import playwright, pytest
from test_data.swag_labs_data import STANDARD_USER
from pages.login_page import LoginPage

def test_individual_product(page):
    # login with standard user credentials
    login = LoginPage(page)
    login.login_with_standard_user()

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
    
    
