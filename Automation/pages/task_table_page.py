from typing import cast

from playwright.sync_api import Page,expect
from pages.base_page import BasePage



class taskTablePage(BasePage):
    def __init__(self,page:Page):
        super().__init__(page)

        self.add_button = page.locator("#add-task")
        self.error_msg = page.locator("#err-task")
        self.input_task_box = page.get_by_placeholder("New task")
        self.add_task_name = page.locator("tbody tr:nth-child(3) td:nth-child(2)")
        self.delete_task = page.locator(".del").nth(1)
        self.row_count = page.locator("tbody tr")

    def add_empty_task(self):
        self.add_button.click()
        expect(self.error_msg).to_have_text("Task cannot be empty")
        return self

    def add_new_task(self):
        self.input_task_box.clear()
        self.input_task_box.fill("Amit")
        self.add_button.click()
        value = self.add_task_name.inner_text()
        print(value)
        expect(self.add_task_name).to_have_text(value)



    def delete_task_added(self):
        expect(self.row_count.first).to_be_visible()  # wait for the table to load
        before = self.row_count.count()
        print(before)

        self.delete_task.click()

        expect(self.row_count).to_have_count(before - 1)

