import playwright, pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.product_page import ProductPage

def test_individual_product(page):
    # login with standard user credentials
    login = LoginPage(page)
    login.login_with_standard_user()

    # Create an instance of the InventoryPage class
    inventory = InventoryPage(page)
    product = ProductPage(page)

    #verify 1st items on the list - used parent and child locator to get the product name
    product_name = inventory.inventory_item1_child.text_content()
    assert product.product_name_text == product_name

    #verify the product description of the 1st item on the list
    assert product.product_desc_text == inventory.inventory_item1_desc.text_content()

    #select 1st item on the list and navigate to the product details page
    inventory.inventory_item1_child.click()

    #verify the product details page
    assert product.product_name.text_content() == product.product_name_text
    assert product.product_desc.text_content() == product.product_desc_text
    assert product.product_price.text_content() == product.product_price_text
    
