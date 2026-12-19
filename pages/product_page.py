class ProductPage:
    def __init__(self, page):
        self.page = page
        # variables for the product details
        self.product_name_text = "Sauce Labs Backpack"
        self.product_desc_text = "carry.allTheThings() with the sleek, streamlined Sly Pack that melds uncompromising style with unequaled laptop and tablet protection."
        self.product_price_text = "$29.99"

        # Locators for the product details
        self.product_name = page.locator("//div[@class='inventory_details_name large_size']")
        self.product_desc = page.locator("//div[@class='inventory_details_desc large_size']")
        self.product_price = page.locator("//div[@class='inventory_details_price']")
