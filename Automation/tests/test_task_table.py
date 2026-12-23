import pytest
from playwright.sync_api import expect,Page
from pages.task_table_page import taskTablePage

class TestTaskTable:


    def test_add_empty_task(self,page:Page):
        self.task_table = taskTablePage(page)
        self.task_table.add_empty_task()

    @pytest.mark.dependency(name="test_add_task")
    def test_add_task(self,page:Page):
        self.task_table = taskTablePage(page)
        self.task_table.add_new_task()

    @pytest.mark.dependency(depends=["test_add_task"])
    def test_delete_task(self,page:Page):
        self.task_table = taskTablePage(page)
        page.wait_for_timeout(5000)
        self.task_table.delete_task_added()

