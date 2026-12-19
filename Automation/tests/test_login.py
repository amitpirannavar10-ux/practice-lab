import pytest
from playwright.sync_api import expect,Page

from pages import base_page
from pages.base_page import BasePage
from pages.login_page import LoginPage


def test_login(page: Page):
    login_page = LoginPage(page)
    login_page.login("admin", "Admin@123")
    page.wait_for_timeout(5000)
    login_page.verify_login()

def test_invalid_login(page: Page):
    login_page = LoginPage(page)
    login_page.login("admin", "Admin@")
    page.wait_for_timeout(5000)
    login_page.invalid_login()

def test_login_with_empty_credentials(page: Page):
    login_page = LoginPage(page)
    login_page.login("", "")
    login_page.required_credentials()
    page.wait_for_timeout(5000)

def test_login_with_username_only(page: Page):
    login_page = LoginPage(page)
    login_page.login("admin", "")
    login_page.required_credentials()
    page.wait_for_timeout(5000)

def test_password_type(page: Page):
    login_page = LoginPage(page)
    login_page.expect_password_type()

def test_remember_me(page: Page):
    login_page = LoginPage(page)
    login_page.remember_me_button_check()
    page.wait_for_timeout(5000)
    login_page.remember_me_button_unchecked()
    page.wait_for_timeout(5000)

def test_login_button_visible(page: Page):
    login_page = LoginPage(page)
    login_page.login_button_visible()

