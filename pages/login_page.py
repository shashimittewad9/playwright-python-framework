from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    path = "/"

    @property
    def username(self):
        return self.page.get_by_placeholder("Username")

    @property
    def password(self):
        return self.page.get_by_placeholder("Password")

    @property
    def login_button(self):
        return self.page.get_by_role("button", name="Login")

    @property
    def error(self):
        return self.page.locator("[data-test='error']")

    def login(self, username: str, password: str):
        self.log.info("Logging in as %s", username or "<empty>")
        self.username.fill(username)
        self.password.fill(password)
        self.login_button.click()

    def expect_error(self, text: str):
        expect(self.error).to_contain_text(text)
