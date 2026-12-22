class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.filter_option_low_to_high = "lohi"
        self.filter_option_high_to_low = "hilo"
        self.filter_option_Z_to_A = "za"
        self.price_lowest = "$7.99"
        self.price_highest = "$49.99"

        # Locators for the first inventory item, including parent and child locators
        self.inventory_item1_parent = page.locator("//div[@class='inventory_item'][1]")
        self.inventory_item1_child = self.inventory_item1_parent.locator("//div[@class='inventory_item_name ']")
        self.inventory_item1_desc = self.inventory_item1_parent.locator("//div[@class='inventory_item_desc']")
        
        # For sorting page
        self.filter_dropdown = page.locator("//select")
        self.firstItem_price = page.locator("//div[@class='inventory_item'][1]//div[@class='inventory_item_price']")
        self.lastItem_price = page.locator("//div[@class='inventory_item'][5]//div[@class='inventory_item_price']")

        # For add item
        self.add_item_to_cart_button = page.locator("id=add-to-cart-sauce-labs-backpack")
                # Locators for the shopping cart link and badge
                # uaing parent-child locator strategy to locate the shopping cart badge
        self.shopping_cart_link = page.locator("//a[@class='shopping_cart_link']")
        self.shopping_cart_badge = self.shopping_cart_link.locator("//span[@class='shopping_cart_badge']")

            
    def sorting_high_to_low(self):
        highest_val = self.firstItem_price.inner_text()
        lowest_val = self.lastItem_price.inner_text()
        price_value = float(highest_val.replace("$", ""))
        print(price_value)
        print(type(price_value))

    def sorting_low_to_high(self):
        lowest_val = self.firstItem_price.inner_text()
        highest_val = self.lastItem_price.inner_text()
        price_value = float(highest_val.replace("$", ""))
        print(price_value)
        print(type(price_value))
    
 
"""
        # for select the last item
        self.inventory_last_item_parent = page.locator("//div[@class='inventory_item_label'][6]/a")
        self.inventory_last_item_child = self.inventory_last_item_parent.locator("//div[@class='inventory_item_name']")
        self.lastItem_productList = self.inventory_last_item_child
        
        #######self.filter_applied_price_1st_product = page.locator("id=item_2_title_link")
        #######self.filter_applied_price_last_product = page.locator("id=item_5_title_link")

       
        

       """ 