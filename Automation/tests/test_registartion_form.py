import pytest
from playwright._impl import page
from playwright.sync_api import expect,Page
from pages import registration_form
from pages.registration_form import Registration_form

def test_verify_registration_text(page:Page):
    registration_form = Registration_form(page)
    registration_form.check_registration_text_visible()

def test_fill_registration_form(page:Page):
    registration_form = Registration_form(page)
    registration_form.full_name_input()
    registration_form.email_address()
    registration_form.age_fill()
    registration_form.male_gender_selection()
    registration_form.country_selection_dropdown()
    registration_form.skills_dropdown_selection()
    registration_form.bio_input()
    registration_form.dateofbirth_dropdown()
    registration_form.accept_terms()
    registration_form.submit_button_click()
    page.wait_for_timeout(10000)

def test_no_fill_registration_form(page:Page):
    registration_form = Registration_form(page)
    registration_form.submit_form()
    registration_form.expect_empty_form_errors()

def test_fill_name_with_one_character(page:Page):
    registration_form = Registration_form(page)
    registration_form.fill_full_name_with_one_character()

def test_fill_full_name_with_31_characters(page:Page):
    registration_form = Registration_form(page)
    registration_form.fill_full_name_with_31_characters()
    page.wait_for_timeout(10000)

def test_gender_selection(page:Page):
    registration_form = Registration_form(page)
    registration_form.submit_form()
    registration_form.no_gender_selection()


def test_gender_selection_male(page:Page):
    registration_form = Registration_form(page)
    registration_form.male_gender_selection()
    page.wait_for_timeout(10000)

def test_all_gender_selection(page:Page):
    registration_form = Registration_form(page)
    registration_form.radio_button_selection()
    page.wait_for_timeout(10000)

def test_select_country(page:Page):
    registration_form = Registration_form(page)
    registration_form.select_country()
    page.wait_for_timeout(5000)

def test_select_skill(page:Page):
    registration_form = Registration_form(page)
    registration_form.multi_selection()
    page.wait_for_timeout(5000)

def test_terms(page:Page):
    registration_form = Registration_form(page)
    registration_form.terms_accepted()
    page.wait_for_timeout(5000)

def test_bio_text(page:Page):
    registration_form = Registration_form(page)
    registration_form.bio_text_entry()
    page.wait_for_timeout(5000)

def test_reset_registration_form(page:Page):
    registration_form = Registration_form(page)
    registration_form.reset_registration_form()
    page.wait_for_timeout(10000)







