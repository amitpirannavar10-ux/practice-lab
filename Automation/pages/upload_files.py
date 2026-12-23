from pathlib import Path
from playwright.sync_api import expect,Page
from pages.base_page import BasePage

FILE_PATH = Path(__file__).resolve().parent.parent / "data" / "jd.docx"

class uploadFilesPage(BasePage):
    def __init__(self,page: Page):
        super().__init__(page)

        self.upload_file = page.locator("#file-input")
        self.file_name = page.locator("#file-name")
        self.drag_source = page.locator("#drag-src")
        self.drag_target = page.locator("#drop-target")
        self.frame = page.frame_locator("#demo-frame")
        self.frame_on = self.frame.locator("#frame-btn")
        self.frame_msg = self.frame.locator("#frame-msg")
        self.keyboard_click = page.locator("#key-input")
        self.keyboard_msg = page.locator("#key-out")


    def keyboard_click_input_box(self):
        self.keyboard_click.click()
        self.page.wait_for_timeout(5000)
        self.page.keyboard.type("Amit")
        expect(self.keyboard_msg).to_have_text("Key: t")


    def file_uploaded(self):
        self.upload_file.set_input_files("data/jd.docx")
        self.page.wait_for_timeout(5000)
        expect(self.file_name).to_have_text("jd.docx")

    def drag_and_drop(self):
        self.drag_source.drag_to(self.drag_target)
        self.page.wait_for_timeout(5000)
        expect(self.drag_target).to_have_text("Dropped!")

    def frame_click(self):
        self.frame_on.click()
        self.page.wait_for_timeout(5000)
        expect(self.frame_msg).to_have_text("Frame clicked")




