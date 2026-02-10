import re
from pathlib import Path
from playwright.sync_api import Page, expect


class PartnerTaskManagementPage:
    def __init__(self, page: Page):
        self.page = page

        self.spinner = self.page.locator("//div[@class='sk-circle']")
        self.search_input = page.locator(
            "xpath=//input[@id='tb-search']"
        )
        self.task_name_link = page.locator("xpath=//span[@class='redirect-detail link text-limit']")
        self.draft_editor = page.locator("xpath=//div[@aria-label='Rich Text Editor, main']").first
        self.attach_input = page.locator(
            "xpath=//input[@id='assetsFieldHandle']"
        )
        self.btn_submit = page.locator("xpath=//button[normalize-space()='Submit']")
        self.badge_submitted = page.locator("xpath=//p[normalize-space()='Submitted']")

        self.deliverable_editor = page.locator("xpath=//div[@aria-label='Rich Text Editor, main']").first

        self.post_upload = page.locator("xpath=//button[normalize-space()='Upload']")

        self.select_post = page.locator("xpath=//div[@id='sl-select-post']//div[@class='content-dropdown']")
        self.select_channel = page.locator("xpath=//div[@id='sl-select-post']//div[@class='item']").first
        self.post = page.locator("xpath=//div[@class='select-post-column']//div[1]//div[1]//img[1]").first
        self.btn_select = page.locator("xpath=//span[normalize-space()='Select']").first



    def goto_task_management(self):
        self.page.goto("https://partner.qa.permate.com/task-management", wait_until="domcontentloaded")
        self._dismiss_annoying_popups()

    def open_task_detail_by_task_id(self, task_id: str):
        self._dismiss_annoying_popups()
        self.spinner.wait_for(state="hidden", timeout=30000)
        # fill search
        self.search_input.click()
        self.search_input.fill(str(task_id))
        self.search_input.press("Enter")
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(1000)
        self.task_name_link.click()


    def submit_draft(self, image_path: Path, content: str = "Draft"):
        self._dismiss_annoying_popups()
        self.spinner.wait_for(state="hidden", timeout=30000)
        expect(self.draft_editor).to_be_visible(timeout=30000)
        self.draft_editor.click()
        self.page.keyboard.press("Control+A")
        self.page.keyboard.type(content)

        expect(self.attach_input).to_be_visible(timeout=30000)
        self.attach_input.scroll_into_view_if_needed()
        self.attach_input.set_input_files(str(image_path))
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(5000)

        # submit
        expect(self.btn_submit).to_be_enabled(timeout=30000)
        self.btn_submit.click()
        self.spinner.wait_for(state="hidden", timeout=30000)

        # verify Submitted
        expect(self.badge_submitted).to_be_visible(timeout=30000)


    def submit_deliverable(self, image_path: Path, content: str = "Deliverable"):
        self._dismiss_annoying_popups()
        self.spinner.wait_for(state="hidden", timeout=30000)
        expect(self.deliverable_editor).to_be_visible(timeout=30000)
        self.deliverable_editor.click()
        self.page.keyboard.press("Control+A")
        self.page.keyboard.type(content)

        expect(self.attach_input).to_be_visible(timeout=30000)
        self.attach_input.scroll_into_view_if_needed()
        self.attach_input.set_input_files(str(image_path))
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(5000)

        # post
        self.post_upload.scroll_into_view_if_needed()
        self.post_upload.click()
        self.page.wait_for_timeout(1000)
        expect(self.select_post).to_be_visible(timeout=30000)
        self.select_post.click()
        self.page.wait_for_timeout(1000)
        self.select_channel.click()
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.post.click()
        self.btn_select.click()
        self.page.wait_for_timeout(2000)

        # submit
        expect(self.btn_submit).to_be_enabled(timeout=30000)
        self.btn_submit.click()
        self.spinner.wait_for(state="hidden", timeout=30000)

        # verify Submitted
        expect(self.badge_submitted).to_be_visible(timeout=30000)

    def _dismiss_annoying_popups(self):
        # popup “Congratulations… Close”
        close_btn = self.page.get_by_role("button", name=re.compile(r"^\s*Close\s*$", re.I)).first
        if close_btn.count() > 0:
            try:
                if close_btn.is_visible():
                    close_btn.click()
            except Exception:
                pass
