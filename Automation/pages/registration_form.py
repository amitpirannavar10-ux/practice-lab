import time

from playwright.sync_api import Page, expect
from pages.base_page import BasePage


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
        self.error_message = page.locator(".error")
        self.gender_error = page.locator("#err-gender")
        self.gender_selection = page.get_by_label("Male")
        self.radio_button = page.locator("[type='radio']")
        self.reset_button = page.locator("#reset-btn")

    def reset_registration_form(self):
        self.submit_button.click()
        time.sleep(5)
        expect(self.gender_error).to_be_visible()
        self.reset_button.click()
        self.gender_error.is_hidden()

    def bio_text_entry(self):
        self.bio.fill("10kewfnjgfndjfnjfnsdnmscnmsdcvnmscnmscmscvnmsnmdnmdnmnmdfnmfnmsdfnsmdfnmsfnmsfdnmdfnsmdfnsmdfnmsdfnms")
        value = self.bio.input_value()
        print(value)
        return expect(self.bio).to_have_value(value)

    def terms_accepted(self):
        self.terms.check()
        return self.terms.is_checked()

    def multi_selection(self):
        self.skills.select_option(["Python","Java","JavaScript"])
        expect(self.skills).to_have_values(["Python","Java","JavaScript"])

    def select_country(self):
        #self.country_selection.select_option(label="India")
        #self.country_selection.select_option(value="IN")
        self.country_selection.select_option(index=1)
        value  = self.country_selection.nth(0).input_value()
        print(value)
        return expect(self.country_selection.nth(0)).to_have_value(value)

    def radio_button_selection(self):
        for i in range(self.radio_button.count()):
            if self.radio_button.nth(i).is_checked():
                self.radio_button.nth(i).uncheck()
                self.page.wait_for_timeout(5000)
            else:
                self.radio_button.nth(i).check()
                self.page.wait_for_timeout(5000)
        return self

    def male_gender_selection(self):
        self.gender_selection.check()
        self.gender_error.is_checked()
        expect(self.gender_selection).to_be_checked()
        return self


    def no_gender_selection(self):
        expect(self.gender_error).to_have_text("Select gender")
        return self

    def fill_full_name_with_31_characters(self):
        self.full_name.fill("qwsedrftgyhujikolpjuhygtfrdeswa")
        self.submit_button.click()
        expect(self.page.locator("#err-name")).to_have_text("Name must be 2-30 characters")
        return self


    def expect_empty_form_errors(self):
        expect(self.error_message).to_have_text([
            "Name must be 2-30 characters",
            "Invalid email",
            "Age must be 18-60",
            "Select gender",
            "Select country",
            "Accept terms",
            "",
        ])
        return self

    def fill_full_name_with_one_character(self):
        self.full_name.fill("A")
        self.submit_button.click()  # triggers the validation
        expect(self.page.locator("#err-name")).to_have_text("Name must be 2-30 characters")
        return self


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

    def submit_form(self):
        return  self.submit_button.click()


