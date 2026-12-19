class CartPage:
    def __init__(self,page):
        self.page = page
        # Locators for the cart items
        self.cart_page_url = "https://www.saucedemo.com/cart.html"
        self.cart_item1_parent = page.locator("//div[@class='cart_item'][1]")
        self.cart_item1_child = self.cart_item1_parent.locator("//div[@class='inventory_item_name']")
        
        # Variables to added items to cart
        self.cart_item1_name = "Sauce Labs Backpack"
