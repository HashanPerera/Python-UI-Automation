from test_data.swag_labs_data import STANDARD_USER, INVALID_USER, EMPTY_USER

class LoginPage:
    def __init__(self,page):
        #variables for login page
        self.page_title = "Swag Labs"
        self.base_url = "https://www.saucedemo.com/"
        self.error_message_text_invalid = "Epic sadface: Username and password do not match any user in this service"
        self.error_message_text_empty = "Epic sadface: Username is required"

        # Initialize the LoginPage with the Playwright page object and locators for the login elements
        self.page = page
        self.username_input = page.locator("id=user-name")
        self.password_input = page.locator("id=password")
        self.login_button = page.locator("id=login-button")
        self.error_message = page.locator("//h3[@data-test='error']")

    def navigate(self):
        self.page.goto(self.base_url)

    def login(self, username, password):
        self.username_input.fill(username)
        self.password_input.fill(password)
        self.login_button.click()

    def login_with_standard_user(self):
        self.navigate()
        self.login(STANDARD_USER["username"], STANDARD_USER["password"])

    def login_with_invalid_user(self):
        self.navigate()
        self.login(INVALID_USER["username"], INVALID_USER["password"])

    def login_with_empty_user(self):
        self.navigate()
        self.login(EMPTY_USER["username"], EMPTY_USER["password"])