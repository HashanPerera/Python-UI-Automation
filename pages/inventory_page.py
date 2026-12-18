class InventoryPage:
    def __init__(self, page):
        self.page = page
        # Locators for the first inventory item, including parent and child locators
        self.inventory_item1_parent = page.locator("//div[@class='inventory_item'][1]")
        self.inventory_item1_child = self.inventory_item1_parent.locator("//div[@class='inventory_item_name ']")
        self.inventory_item1_desc = self.inventory_item1_parent.locator("//div[@class='inventory_item_desc']")
