import pytest
from playwright.sync_api import Page, Playwright


class BasePage:
    """Common behaviour shared by every page object."""
    URL = "http://127.0.0.1:5001/"

    def __init__(self, page: Page):
        self.page = page

    def open(self):
        self.page.goto(self.URL)
        return self
    def launch_browser(self,playwright: Playwright):
        browser = playwright.chromium.launch(headless=True)
        context = browser.new_context()
        page = context.new_page()
        self.page.goto(self.URL)
        yield
        page.close()
        browser.close()


    @property
    def title(self) -> str:
        return self.page.title()
