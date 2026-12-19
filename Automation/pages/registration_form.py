from encodings import search_function

from playwright.sync_api import Page, expect
from pages.base_page import BasePage
from pages.dashboard_page import DashboardPage


class Registration_form(BasePage):
    URL = "http://127.0.0.1:5001/"

    def __init__(self, page: Page):
        super().__init__(page)

        self.registration_text = page.get_by_text("2. Registration Form")
        self.full_name = page.get_by_placeholder("Full name")
        self.email = page.get_by_placeholder("Email address")
        self.age = page.get_by_placeholder("Age")
        self.male_gender = page.locator("[value='male']")
        self.country_selection = page.locator("#country")
        self.skills = page.locator("#skills")
        self.bio = page.locator("#bio")
        self.dateofbirth = page.locator("[type='date']")
        self.terms = page.locator("#terms")
        self.submit_button = page.locator("#submit-btn")
        self.form_success = page.locator("#form-success")


    def check_registration_text_visible(self):
        return expect(self.registration_text).to_be_visible()

    def full_name_input(self):
        self.full_name.fill("Amit")
        value = self.full_name.input_value()
        return expect(self.full_name).to_have_value(value)

    def email_address(self):
        self.email.fill("amitpirannavar10@gmail.com")
        value = self.email.input_value()
        return expect(self.email).to_have_value(value)

    def age_fill(self):
        self.age.fill("18")
        value = self.age.input_value()
        return expect(self.age).to_have_value(value)

    def male_gender_selection(self):
        self.male_gender.check()
        return expect(self.male_gender).to_be_checked()

    def country_selection_dropdown(self):
        self.country_selection.click()
        self.country_selection.select_option(value='IN')
        value = self.country_selection.input_value()
        return expect(self.country_selection).to_have_value(value)

    def skills_dropdown_selection(self):
        self.skills.select_option(["Python","Java","JavaScript"])
        #return expect(self.skills).to_have_text(["Python","Java","JavaScript"])

    def bio_input(self):
        self.bio.fill("About me")
        value = self.bio.input_value()
        return expect(self.bio).to_have_value(value)

    def dateofbirth_dropdown(self):
        self.dateofbirth.fill("1998-12-01")
        value = self.dateofbirth.input_value()
        return expect(self.dateofbirth).to_have_value(value)

    def accept_terms(self):
        self.terms.check()
        return expect(self.terms).to_be_checked()

    def submit_button_click(self):
        self.submit_button.click()
        return expect(self.form_success).to_have_text("Registration successful for Amit")





