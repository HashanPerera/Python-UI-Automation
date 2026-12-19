import playwright, pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_item_to_cart(page):
    # login to the application using valid credentials
    login_page = LoginPage(page)
    login_page.login_with_standard_user()

    # Add an item to the cart
    inventory_page = InventoryPage(page)
    inventory_page.add_item_to_cart_button.click()

    # Verify that the item is added to the cart by checking the cart badge count
    assert inventory_page.shopping_cart_badge.text_content() == "1"

    # verify the cart page
    cart_page = CartPage(page)
    page.goto(cart_page.cart_page_url)
    assert cart_page.cart_item1_child.text_content() == cart_page.cart_item1_name
