import pytest
from playwright.sync_api import Page

from pages.dialogs_page import DialogsPage

def test_alert_button_action(page: Page):
    dialog = DialogsPage(page)
    dialog.alert_button_action()

def test_confirm_alert_button_action(page: Page):
    dialog = DialogsPage(page)
    dialog.accept_confirm()
    dialog.dismiss_confirm()

def test_prompt_alert_button_action(page: Page):
    dialog = DialogsPage(page)
    dialog.prompt_confirm()
    dialog.prompt_cancel()
