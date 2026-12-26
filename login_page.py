class LoginPage:
    def __init__(self, page):
        self.page = page
        self.username = page.locator("#user-name")
        self.password = page.locator("#password")
        self.button = page.locator("#login-button")

    def login(self, username, password):
        self.page.goto("https://www.saucedemo.com")
        self.username.fill(username)
        self.password.fill(password)
        self.button.click()
