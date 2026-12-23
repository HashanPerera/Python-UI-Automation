import playwright, pytest

class CartPage:
    def __init__(self,page):
        self.page = page

        # Variables to added items to cart
        # remove-sauce-labs-backpack
        self.cart_item1_name = "Sauce Labs Backpack"
        self.cart_page_url = "https://www.saucedemo.com/cart.html"
       
        # Locators for the cart items
        self.cart_link = page.locator("//a[@class='shopping_cart_link']")
        self.cart_item1_parent = page.locator("//div[@class='cart_item'][1]")
        self.cart_item1_child = self.cart_item1_parent.locator("//div[@class='inventory_item_name']")
        self.Sauce_Labs_Backpack_item_remove_button = page.locator("id=remove-sauce-labs-backpack")    

        self.cart_parent = page.locator("//a[@class='shopping_cart_link']")
        self.cart_child = self.cart_parent.locator("//span[@class='shopping_cart_badge']")
        
        self.checkout_button = page.locator("id=checkout")

    def move_to_cart_page(self):
        self.page.goto(self.cart_page_url)

    def check_val(self):
       val = self.page.locator("//div[@class='cart_item']").count()
       return val
    
  