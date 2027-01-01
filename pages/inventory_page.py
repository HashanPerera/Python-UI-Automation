class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.filter_option_low_to_high = "lohi"
        self.filter_option_high_to_low = "hilo"
        self.filter_option_Z_to_A = "za"
        self.filtered_ZtoA_1st_item_name = "Test.allTheThings() T-Shirt (Red)"
        self.filtered_ZtoA_4th_item_name = "Sauce Labs Bolt T-Shirt"

        # Locators for the first inventory item, including parent and child locators
        self.inventory_item1_parent = page.locator("//div[@class='inventory_item'][1]")
        self.inventory_item1_child = self.inventory_item1_parent.locator("//div[@class='inventory_item_name ']")
        self.inventory_item1_desc = self.inventory_item1_parent.locator("//div[@class='inventory_item_desc']")
        
        self.inventory_item1_parent = page.locator("//div[@class='inventory_item'][]")
        self.inventory_item1_child = self.inventory_item1_parent.locator("//div[@class='inventory_item_name ']")
        self.inventory_item1_desc = self.inventory_item1_parent.locator("//div[@class='inventory_item_desc']")
        
        # For sorting page only
        self.filter_dropdown = page.locator("//select")
        self.firstItem_price = page.locator("//div[@class='inventory_item'][1]//div[@class='inventory_item_price']")
        self.lastItem_price = page.locator("//div[@class='inventory_item'][5]//div[@class='inventory_item_price']")
        self.midItem_parent = page.locator("//div[@class='inventory_item'][4]")
        self.midItem_price_child = self.midItem_parent.locator("//div[@class='inventory_item_price']")
        self.midItem_name_child = self.midItem_parent.locator("//div[@class='inventory_item_name ']")
        self.firstItem_name = page.locator("//div[@class='inventory_item'][1]//div[@class='inventory_item_name ']")

        # For add item
        self.add_firstItem_to_cart_button = page.locator("id=add-to-cart-sauce-labs-backpack")
        self.add_midItem_to_cart_button = self.midItem_parent.locator("//button[1]")
                # Locators for the shopping cart link and badge
                # uaing parent-child locator strategy to locate the shopping cart badge
        self.shopping_cart_badge = page.locator("//span[@class='shopping_cart_badge']")

            
    def sorting_high_to_low(self):
        highest_val = self.firstItem_price.inner_text()
        mid_val = self.midItem_price_child.inner_text()
        lowest_val = self.lastItem_price.inner_text()

        highest_price = float(highest_val.replace("$", ""))
        mid_price = float(mid_val.replace("$", ""))
        lowest_price = float(lowest_val.replace("$",""))

        assert highest_price > mid_price and mid_price > lowest_price

    def sorting_low_to_high(self):
        lowest_val = self.firstItem_price.inner_text()
        mid_val = self.midItem_price_child.inner_text()
        highest_val = self.lastItem_price.inner_text()

        lowest_price = float(lowest_val.replace("$",""))
        mid_price = float(mid_val.replace("$", ""))
        highest_price = float(highest_val.replace("$", ""))

        assert lowest_price < mid_price < highest_price
    
    def sorting_Z_to_A(self):
        assert self.firstItem_name == self.filtered_ZtoA_1st_item_name 
        assert self.midItem_name_child == self.filtered_ZtoA_4th_item_name

    def add_one_item_to_cart(self):
        self.add_firstItem_to_cart_button.click()
        assert self.shopping_cart_badge.text_content() == "1"

    def add_multiple_item_to_cart(self):
        self.add_firstItem_to_cart_button.click()
        self.add_midItem_to_cart_button.click()
        assert self.shopping_cart_badge.text_content() == "2"

