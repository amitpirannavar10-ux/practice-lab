import pytest
from playwright.sync_api import Page

from pages.dynamic_elements_page import DynamicElementsPage


def test_dynamic_elements_page(page: Page):
    dynamic_elements_page = DynamicElementsPage(page)
    dynamic_elements_page.load_button_actions()
    page.wait_for_timeout(5000)

def test_toggle_button_action(page: Page):
    dynamic_elements_page = DynamicElementsPage(page)
    dynamic_elements_page.toggle_button_actions()
    page.wait_for_timeout(2000)

