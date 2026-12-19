import pytest
from playwright.sync_api import expect,Page

from pages.registration_form import Registration_form



@pytest.mark.skip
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

