
import pytest
from pages.mouse_actions_page import mouse_actions_page
from playwright.sync_api import expect ,Page

def test_mouse_actions(page:Page):
    mouse_actions = mouse_actions_page(page)
    mouse_actions.click_three_times()
    page.wait_for_timeout(5000)

def test_double_click(page:Page):
    mouse_actions = mouse_actions_page(page)
    mouse_actions.double_click_button()
    page.wait_for_timeout(5000)