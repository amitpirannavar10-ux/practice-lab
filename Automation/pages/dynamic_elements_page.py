from playwright.sync_api import expect,Page

from pages.base_page import BasePage

class DynamicElementsPage(BasePage):
    def __init__(self,page:Page):
        super().__init__(page)

        self.load_button = page.locator("#load-btn")
        self.load_button_msg = page.locator("#delayed")
        self.toggle_button = page.locator("#toggle-btn")
        self.toggle_button_msg = page.locator("#toggle-box")


    def load_button_actions(self):
        self.load_button.click()
        self.page.wait_for_timeout(5000)
        expect(self.load_button_msg).to_contain_text("Loaded content!")

    def toggle_button_actions(self):
        for i in range(4):
            self.toggle_button.click()
        expect(self.toggle_button_msg).to_contain_text("I am visible")





