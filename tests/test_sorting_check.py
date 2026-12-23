def test_sorting_items_price_low_to_high(login_page, inventory_page):
    # login to the application using valid credentials
    login_page.login_with_standard_user()

    # select the filter dropdown and choose "Price (low to high)"
    inventory_page.filter_dropdown.select_option(inventory_page.filter_option_low_to_high)

    #verify 1st and last item
    inventory_page.sorting_low_to_high()

def test_sorting_items_high_to_low(login_page, inventory_page):
     # login to the application using valid credentials
    login_page.login_with_standard_user()

    # select the filter dropdown and choose "Price (low to high)"
    inventory_page.filter_dropdown.select_option(inventory_page.filter_option_high_to_low)

    #verify 1st items on the list with applied filter
    inventory_page.sorting_high_to_low()
    
def tes_sorting_items_Z_to_A(login_page, inventory_page):
    #login to application with valid user
    login_page.login_with_standard_user()

    #select the filer dropdown and choose "Z to A"
    inventory_page.filter_dropdown.select_option(inventory_page.flter_option_Z_to_A)

    #verify 1st and 4th item's name
    inventory_page.sorting_Z_to_A()

