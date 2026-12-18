import playwright, pytest
from test_data.swag_labs_data import STANDARD_USER
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_page import ProductPage

def test_individual_product(page):
    # login with standard user credentials
    login = LoginPage(page)
    login.login_with_standard_user()

    # Create an instance of the InventoryPage class
    inventory = InventoryPage(page)

    #verify 1st items on the list - used parent and child locator to get the product name
    product_name = inventory.inventory_item1_child.text_content()
    assert "Sauce Labs Backpack" == product_name

    #verify the product description of the 1st item on the list
    assert "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection." == inventory.inventory_item1_desc.text_content()

    #select 1st item on the list and navigate to the product details page
    inventory.inventory_item1_child.click()

    #verify the product details page
    product = ProductPage(page)
    assert product.product_name.text_content() == "Sauce Labs Backpack"
    assert product.product_desc.text_content() == "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection."
    assert product.product_price.text_content() == "$29.99"
    
    
