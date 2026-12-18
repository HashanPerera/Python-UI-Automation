from test_data.swag_labs_data import STANDARD_USER, INVALID_USER, EMPTY_USER

class LoginPage:
    def __init__(self,page):
        self.page = page
        self.username_input = page.locator("id=user-name")
        self.password_input = page.locator("id=password")
        self.login_button = page.locator("id=login-button")
        self.error_message = page.locator("//h3[@data-test='error']")
        self.base_url = "https://www.saucedemo.com/"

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