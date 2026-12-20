from playwright.sync_api import expect, Page
from pages.base_page import BasePage


class MouseActionsPage(BasePage):
    URL = "/"                                       # the home page has the mouse buttons

    def __init__(self, page: Page):
        super().__init__(page)
        self.click_button = page.locator("#click-btn")
        self.click_count = page.locator("#click-count")
        self.double_click_btn = page.locator("#dbl-btn")        # renamed, see note below
        self.double_clicked_msg = page.locator("#dbl-msg")

    def click_three_times(self):
        for _ in range(3):
            self.click_button.click()
        expect(self.click_count).to_have_text("3")
        return self

    def double_click_button(self):
        self.double_click_btn.dblclick()
        expect(self.double_clicked_msg).to_have_text("Double clicked")
        return self