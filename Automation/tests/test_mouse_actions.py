
import pytest
from pages.mouse_actions_page import MouseActionsPage
from playwright.sync_api import expect ,Page

def test_mouse_actions(page:Page):
    mouse_actions = MouseActionsPage(page)
    mouse_actions.click_three_times()
    page.wait_for_timeout(5000)

def test_double_click(page:Page):
    mouse_actions = MouseActionsPage(page)
    mouse_actions.double_click_button()
    page.wait_for_timeout(5000)

def test_right_click(page:Page):
    mouse_actions = MouseActionsPage(page)
    mouse_actions.right_click_button()

def test_hover_button(page:Page):
    mouse_actions = MouseActionsPage(page)
    mouse_actions.hover_on_button()
    page.wait_for_timeout(5000)

def test_disable_button(page:Page):
    mouse_actions = MouseActionsPage(page)
    mouse_actions.disable_button_state()
    page.wait_for_timeout(5000)

def test_enable_button(page:Page):
    mouse_actions = MouseActionsPage(page)
    mouse_actions.enable_checkbox_state()
    page.wait_for_timeout(5000)