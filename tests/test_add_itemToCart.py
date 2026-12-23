
def test_add_item_to_cart(login_page, inventory_page, cart_page):
    # login to the application using valid credentials
    login_page.login_with_standard_user()

    # Add an item to the cart
    inventory_page.add_firstItem_to_cart_button.click()

    # Verify that the item is added to the cart by checking the cart badge count
    assert inventory_page.shopping_cart_badge.text_content() == "1"

    # verify the cart page
    cart_page.move_to_cart_page()
    assert cart_page.cart_item1_child.text_content() == cart_page.cart_item1_name

def test_add_multiple_Item_to_cart(login_page, inventory_page, cart_page):

    #login with valid user
    login_page.login_with_standard_user()

    # Add multiple item to cart
    inventory_page.add_firstItem_to_cart_button.click()
    inventory_page.add_midItem_to_cart_button.click()

    # Verify that the items are added to the cart by checking the cart badge count
    assert inventory_page.shopping_cart_badge.text_content() == "2"

    # verify the cart page\
    cart_page.move_to_cart_page()
    val = cart_page.check_val()
    assert val == 2
   
