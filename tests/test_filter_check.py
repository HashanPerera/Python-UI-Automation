import playwright, pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_filter_items(page):
    # login to the application using valid credentials
    login_page = LoginPage(page)
    login_page.login_with_standard_user()

    # select the filter dropdown and choose "Price (low to high)"
    inventory_page = InventoryPage(page)
    inventory_page.filter_dropdown.select_option(inventory_page.filter_option_low_to_high)

    #verify 1st items on the list with applied filter
    product_name1 = inventory_page.filter_applied_price_low_product1.text_content()
    assert inventory_page.price_low_product1 == product_name1

    #verify last items on the list with applied filter
    product_name2 = inventory_page.filter_applied_price_high_product1.text_content()
    assert inventory_page.price_high_product1 == product_name2

