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

        self.filter_dropdown = page.locator("//select")
        self.filter_applied_price_low_product1 = page.locator("id=item_2_title_link")
        self.filter_applied_price_high_product1 = page.locator("id=item_5_title_link")