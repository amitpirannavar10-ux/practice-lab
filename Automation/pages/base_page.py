from playwright.sync_api import Page


class BasePage:
    """Common behaviour shared by every page object."""
    URL = "http://127.0.0.1:5001/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)
        return self

    @property
    def title(self) -> str:
        return self.page.title()
