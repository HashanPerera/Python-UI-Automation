def test_remove_item_from_cart(login_page, inventory_page, cart_page):
    # login to the application using valid credentials
    login_page.login_with_standard_user()

    # Add an item to the cart
    inventory_page.add_one_item_to_cart()

    # Verify that the item is added to the cart by checking the cart badge count and moving cart page
    assert inventory_page.shopping_cart_badge.text_content() == "1"
    cart_page.move_to_cart_page()

    #click the remove button to remove the item from the cart
    #cart_page.Sauce_Labs_Backpack_item_remove_button.click()

    # verify that the item is removed from the cart by checking the cart badge count
    #assert cart_page.cart_child.count() == 0 and cart_page.cart_list.count() == 0

def test_remove_multiple_items(login_page, inventory_page, cart_page):
    login_page.login_with_standard_user()
    inventory_page.add_multiple_item_to_cart()
    cart_page.move_to_cart_page()
    val = cart_page.check_val()
    assert val == 2

