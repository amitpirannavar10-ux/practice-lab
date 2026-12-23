import pytest
from playwright.sync_api import Page

from pages.upload_files import uploadFilesPage


class TestFileUploaded:


    def test_upload_files(self,page: Page):
        self.file_upload = uploadFilesPage(page)
        self.file_upload.file_uploaded()

    def test_drag_and_drop(self,page: Page):
        self.file_upload = uploadFilesPage(page)
        self.file_upload.drag_and_drop()

    def test_frame_click(self,page: Page):
        self.file_upload = uploadFilesPage(page)
        self.file_upload.frame_click()

    def test_keyboard_click(self,page: Page):
        self.file_upload = uploadFilesPage(page)
        self.file_upload.keyboard_click_input_box()


