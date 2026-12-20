class InventoryPage:
    def __init__(self, page):
        self.page = page
        self.filter_option_low_to_high = "lohi"
        self.price_low_product1 = "Sauce Labs Onesie"
        self.price_high_product1 = "Sauce Labs Fleece Jacket"

        # Locators for the first inventory item, including parent and child locators
        self.inventory_item1_parent = page.locator("//div[@class='inventory_item'][1]")
        self.inventory_item1_child = self.inventory_item1_parent.locator("//div[@class='inventory_item_name ']")
        self.inventory_item1_desc = self.inventory_item1_parent.locator("//div[@class='inventory_item_desc']")
        
        # Locators for filter dropdown and the first and last items after applying the filter
        self.filter_dropdown = page.locator("//select")
        self.filter_applied_price_low_product1 = page.locator("id=item_2_title_link")
        self.filter_applied_price_high_product1 = page.locator("id=item_5_title_link")

        # Locators for the shopping cart link and badge
        # uaing parent-child locator strategy to locate the shopping cart badge
        self.shopping_cart_link = page.locator("//a[@class='shopping_cart_link']")
        self.shopping_cart_badge = self.shopping_cart_link.locator("//span[@class='shopping_cart_badge']")

        self.add_item_to_cart_button = page.locator("id=add-to-cart-sauce-labs-backpack")