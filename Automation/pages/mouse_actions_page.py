import time

from playwright.sync_api import expect ,Page
from pages.base_page import BasePage


class MouseActionsPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.click_button = page.locator("#click-btn")
        self.click_count = page.locator("#click-count")
        self.double_click = page.locator("#dbl-btn")
        self.double_clicked_msg = page.locator("#dbl-msg")


    def click_three_times(self):
        for i in range(3):
            self.click_button.click()
            time.sleep(3)
        count = self.click_count.inner_text()
        assert int(count) == 3

    def double_click_button(self):
        self.double_click.dblclick()
        msg = self.double_clicked_msg.inner_text()
        assert msg == "Double clicked" ,"wrong msg"




