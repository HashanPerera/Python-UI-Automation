from test_data.swag_labs_data import CHECKOUT_INFO

class CheckOutPage:
    def __init__(self, page):

        #variables for the checkout page
        self.checkout_complete_page_url_end = "/checkout-complete.html"
        self.checkout_page_url = "https://www.saucedemo.com/checkout-step-one.html"
        self.check_out_overview_page_url = "https://www.saucedemo.com/checkout-step-two.html"
        self.checkout_completed_header_text_content = "Thank you for your order!"

        self.first_name = CHECKOUT_INFO["first_name"]
        self.last_name = CHECKOUT_INFO["last_name"]
        self.postal_code = CHECKOUT_INFO["postal_code"]

        # Initialize the CheckOutPage class with the provided page object.
        self.page = page
        self.first_name_input = page.locator("id=first-name")
        self.last_name_input = page.locator("id=last-name")
        self.postal_code_input = page.locator("id=postal-code")
        self.continue_button = page.locator("id=continue")

        self.total_price_label = page.locator("//div[@class='summary_total_label']")
        self.finish_button = page.locator("id=finish")

        self.checkout_complete_page_url = "https://www.saucedemo.com/checkout-complete.html"
        self.header_complete_label = page.locator("//h2[@class='complete-header']")

    #filling out the form
    def filling_checkout_info(self):
        self.first_name_input.fill(self.first_name)
        self.last_name_input.fill(self.last_name)
        self.postal_code_input.fill(self.postal_code)
        self.continue_button.click()
