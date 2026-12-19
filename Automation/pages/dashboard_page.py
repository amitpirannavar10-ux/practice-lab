from playwright.sync_api import Page, expect
from pages.base_page import BasePage


class DashboardPage(BasePage):
    URL = "/dashboard"

    def __init__(self, page: Page):
        super().__init__(page)
        self.welcome = page.locator("#welcome")
        self.logout_button = page.get_by_role("button", name="Logout")

    def welcome_text(self) -> str:
        return self.welcome.inner_text()

    def logout(self):
        from pages.login_page import LoginPage
        self.logout_button.click()
        expect(self.page).to_have_url(lambda u: u.endswith("/login"))
        return LoginPage(self.page)
