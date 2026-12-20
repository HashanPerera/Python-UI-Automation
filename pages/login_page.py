from test_data.swag_labs_data import STANDARD_USER, INVALID_USER, EMPTY_USER
from config import BASE_URL

class LoginPage:
    def __init__(self,page):
        #variables for login page
        self.page_title = "Swag Labs"
        self.base_url = BASE_URL
        self.error_message_text_invalid = "Epic sadface: Username and password do not match any user in this service"
        self.error_message_text_empty = "Epic sadface: Username is required"

        # Initialize the LoginPage with the Playwright page object and locators for the login elements
        self.page = page
        self.username_input = page.locator("id=user-name")
        self.password_input = page.locator("id=password")
        self.login_button = page.locator("id=login-button")
        self.error_message = page.locator("//h3[@data-test='error']")
        self.next_page_url = None

    def navigate(self):
        self.page.goto(self.base_url)

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()
        self.next_page_url = self.page.url

    def login_with_standard_user(self):
        self.navigate()
        self.login(STANDARD_USER["username"], STANDARD_USER["password"]) 
        # verify successful login
        assert self.next_page_url.endswith("/inventory.html")


    def login_with_invalid_user(self):
        self.navigate()
        self.login(INVALID_USER["username"], INVALID_USER["password"])
        # Verify that an error message is displayed
        assert self.error_message.text_content() == self.error_message_text_invalid

    def login_with_empty_user(self):
        self.navigate()
        self.login(EMPTY_USER["username"], EMPTY_USER["password"])
        # Verify that an error message is displayed
        assert self.error_message.text_content() == self.error_message_text_empty
 
 