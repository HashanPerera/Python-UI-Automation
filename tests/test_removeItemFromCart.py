import playwright, pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_remove_item_from_cart(page):
    # login to the application using valid credentials
    loginpage = LoginPage(page)
    loginpage.login_with_standard_user()

    # Add an item to the cart
    inventorypage = InventoryPage(page)
    inventorypage.add_item_to_cart_button.click()

    # Verify that the item is added to the cart by checking the cart badge count and moving cart page
    assert inventorypage.shopping_cart_badge.text_content() == "1"
    inventorypage.shopping_cart_link.click()

    #click the remove button to remove the item from the cart
    cartpage = CartPage(page)
    cartpage.Sauce_Labs_Backpack_item_remove_button.click()

    # verify that the item is removed from the cart by checking the cart badge count
    assert cartpage.cart_child.count() == 0 and cartpage.cart_list.count() == 0