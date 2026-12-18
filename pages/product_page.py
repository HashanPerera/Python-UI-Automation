class ProductPage:
    def __init__(self, page):
        self.page = page
        # Locators for the product details
        self.product_name = page.locator("//div[@class='inventory_details_name large_size']")
        self.product_desc = page.locator("//div[@class='inventory_details_desc large_size']")
        self.product_price = page.locator("//div[@class='inventory_details_price']")
