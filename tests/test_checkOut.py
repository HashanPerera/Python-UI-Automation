import playwright, pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkOut_page import CheckOutPage

def test_checkout(page):
    # login to the application using valid credentials
    login_page = LoginPage(page)
    login_page.login_with_standard_user()

    # Add an item to the cart
    inventory_page = InventoryPage(page)
    inventory_page.add_item_to_cart_button.click()

    # go to the checkout page through the cart page
    cart_page = CartPage(page)
    cart_page.move_to_cart_page()
    cart_page.checkout_button.click()

    # Fill in checkout information
    checkout_page = CheckOutPage(page)
    checkout_page.filling_checkout_info()

    #verify that the user is on the checkout overview page
    assert checkout_page.page.url == checkout_page.check_out_overview_page_url
    assert checkout_page.total_price_label.text_content() == "Total: $32.39"

    checkout_page.finish_button.click()
    assert checkout_page.checkout_complete_page_url.endswith(checkout_page.checkout_complete_page_url_end)
    assert checkout_page.header_complete_label.text_content() == checkout_page.checkout_completed_header_text_content