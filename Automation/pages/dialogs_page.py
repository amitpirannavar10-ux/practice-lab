from playwright.sync_api import expect,Page

from pages.base_page import BasePage


class DialogsPage(BasePage):
    def __init__(self,page:Page) -> None:
        super().__init__(page)

        self.alert_button = page.locator("#alert-btn")
        self.alert_close_msg = page.locator("#dialog-result")
        self.confirm_button = page.locator("#confirm-btn")
        self.confirm_alert_msg = page.locator("#dialog-result")
        self.prompt_button = page.locator("#prompt-btn")
        self.prompt_alert_msg = page.locator("#dialog-result")

    def prompt_confirm(self):
        self.page.once("dialog", lambda dialog: dialog.accept("Amit"))
        self.prompt_button.click()
        expect(self.prompt_alert_msg).to_have_text("Hello, Amit")

    def prompt_cancel(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.prompt_button.click()
        expect(self.prompt_alert_msg).to_have_text("Prompt cancelled")




    def alert_button_action(self):
        self.page.on("dialog",lambda dialog:dialog.accept())
        self.alert_button.click()
        expect(self.alert_close_msg).to_have_text("Alert closed")

    def accept_confirm(self):
        self.page.once("dialog", lambda dialog: dialog.accept())  # handles only the next dialog
        self.confirm_button.click()
        expect(self.confirm_alert_msg).to_have_text("Confirmed")
        return self

    def dismiss_confirm(self):
        self.page.once("dialog", lambda dialog: dialog.dismiss())
        self.confirm_button.click()
        expect(self.confirm_alert_msg).to_have_text("Cancelled")
        return self






