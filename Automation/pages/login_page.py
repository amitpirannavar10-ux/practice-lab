from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage


class LoginPage(BasePage):
    URL = "http://127.0.0.1:5001/"

    def __init__(self, page: Page):
        super().__init__(page)
        # Locators live here only. Tests never touch selectors directly.
        self.username = page.get_by_label("Username")
        self.password = page.get_by_label("Password", exact=True)
        self.show_password = page.get_by_label("Show password")
        self.remember_me = page.get_by_label("Remember me")
        self.forgot_link = page.get_by_role("link", name="Forgot password?")
        self.login_button = page.get_by_test_id("login-button")
        self.error = page.locator("#error-msg")
        self.login_msg = page.locator("#login-msg")
        self.password_type = page.locator("#password")
        self.remember_me_button = page.locator("#remember")

    # ----- actions -----
    def login_button_visible(self):
        expect(self.login_button).to_be_visible()
        return self

    def remember_me_button_check(self):
        self.remember_me_button.check()
        return expect(self.remember_me_button).to_be_checked()

    def remember_me_button_unchecked(self):
        self.remember_me_button.uncheck()
        return expect(self.remember_me_button).not_to_be_checked()

    def enter_credentials(self, username: str, password: str):
        self.username.fill(username)
        self.password.fill(password)
        return self

    def submit(self):
        self.login_button.click()
        return self

    def login(self, username: str, password: str):
        """Fill and submit. Returns self, so use for negative flows."""
        return self.enter_credentials(username, password).submit()
    def verify_login(self):
        return expect(self.login_msg).to_have_text("Welcome, admin!")

    def invalid_login(self):
        return expect(self.login_msg).to_have_text("Invalid credentials")

    def required_credentials(self):
        return expect(self.login_msg).to_have_text("Username and password required")

    def login_with_username(self, username: str):
        return expect(self.login_msg).to_have_text("Username is required")

    def expect_password_type(self):
        return expect(self.password_type).to_have_attribute("type", "password")


    def login_as_admin(self) -> DashboardPage:
        """Happy path. Returns the next page object."""
        self.login("admin", "Admin@123")
        expect(self.page).to_have_url(lambda u: u.endswith("/dashboard"))
        return DashboardPage(self.page)

    def toggle_show_password(self, show: bool = True):
        self.show_password.set_checked(show)
        return self

    def login_with_enter_key(self, username: str, password: str):
        self.enter_credentials(username, password)
        self.password.press("Enter")
        return self

    # ----- state / assertions helpers -----
    def error_text(self) -> str:
        return self.error.inner_text()

    def expect_error(self, message: str):
        expect(self.error).to_have_text(message)
        return self