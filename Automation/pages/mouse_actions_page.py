from playwright.sync_api import expect, Page
from pages.base_page import BasePage


class MouseActionsPage(BasePage):
    # the home page has the mouse buttons

    def __init__(self, page: Page):
        super().__init__(page)
        self.click_button = page.locator("#click-btn")
        self.click_count = page.locator("#click-count")
        self.double_click_btn = page.locator("#dbl-btn")        # renamed, see note below
        self.double_clicked_msg = page.locator("#dbl-msg")
        self.right_click = page.locator("#right-btn")
        self.right_click_msg = page.locator("#right-msg")
        self.hover_button = page.locator("#hover-box")
        self.hover_msg = page.locator("#tooltip")
        self.disable_button = page.locator("#disabled-btn")
        self.enable_checkbox = page.locator("#enable-toggle")


    def disable_button_state(self):
        expect(self.disable_button).to_be_disabled()
        return self

    def enable_checkbox_state(self):
        self.enable_checkbox.check()
        self.disable_button.click()
        expect(self.disable_button).to_have_text("Now clicked")
        expect(self.disable_button).not_to_be_disabled()
        return self


    def hover_on_button(self):
        self.hover_button.hover()
        expect(self.hover_msg).to_have_text("Tooltip text")
        expect(self.hover_msg).to_be_visible()
        return self

    def right_click_button(self):
        self.right_click.click(button="right")
        expect(self.right_click_msg).to_have_text("Right clicked")

    def click_three_times(self):
        for _ in range(3):
            self.click_button.click()
        expect(self.click_count).to_have_text("3")
        return self

    def double_click_button(self):
        self.double_click_btn.dblclick()
        expect(self.double_clicked_msg).to_have_text("Double clicked")
        return self