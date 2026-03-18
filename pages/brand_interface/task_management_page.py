import re
from playwright.sync_api import Page, expect


class BrandTaskManagementPage:
    def __init__(self, page: Page):
        self.page = page

        self.spinner = self.page.locator("//div[@class='sk-circle']")
        self.search_input = self.page.locator("css=input#tb-search")
        self.task_name_link = self.page.locator("xpath=//span[@class='redirect-detail link text-limit']")

        # ==== Task detail (Brand) ====
        self.badge_draft_submitted = self.page.locator(
            "xpath=//p[normalize-space()='Submitted']"
        ).first

        self.badge_deliverable_submitted = self.page.locator(
            "xpath=//p[normalize-space()='Submitted']"
        ).first

        self.feedback_input = self.page.locator("xpath=//textarea[@placeholder='Enter feedback']")

        self.btn_approve_submission = self.page.locator("xpath=//span[normalize-space()='Approve submission']")

        self.btn_yes_modal = self.page.locator("xpath=//button[normalize-space()='Yes']")

        self.badge_draft_completed = self.page.locator(
            "xpath=//p[normalize-space()='Completed']"
        ).first

        self.badge_deliverable_completed = self.page.locator(
            "xpath=//p[normalize-space()='Completed']"
        ).first

        self.create_conversion_booking = self.page.locator(
            "xpath=//span[normalize-space()='Create']"
        ).first

        self.btn_yes_modal = self.page.locator("xpath=//button[normalize-space()='Yes']")

    def partner_link(self, program_name: str):
        self.page.locator(
            f"//span[@class='redirect-detail link text-limit' and normalize-space(text())='{program_name}']"
        ).click()

    def goto_task_management(self):
        self.page.goto("https://brand.qa.permate.com/task", wait_until="domcontentloaded")
        self._dismiss_annoying_popups()

    def open_task_detail_by_task_id(self, task_id: str, partner_name: str = "Kiet Auto1"):
        self._dismiss_annoying_popups()
        self.spinner.wait_for(state="hidden", timeout=30000)

        # search
        expect(self.search_input).to_be_visible(timeout=30000)
        self.search_input.click()
        self.search_input.fill(str(task_id))
        self.search_input.press("Enter")

        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(2000)

        self.task_name_link.click()
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(2000)

        self.partner_link(partner_name)
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(2000)

    def approve_draft(self, feedback: str = "Draft"):
        self._dismiss_annoying_popups()
        self.spinner.wait_for(state="hidden", timeout=30000)

        # Verify Draft đang Submitted
        expect(self.badge_draft_submitted).to_be_visible(timeout=30000)

        # Fill feedback
        expect(self.feedback_input).to_be_visible(timeout=30000)
        self.feedback_input.scroll_into_view_if_needed()
        self.feedback_input.fill(feedback)

        # Approve submission -> Yes
        expect(self.btn_approve_submission).to_be_enabled(timeout=30000)
        self.btn_approve_submission.click()

        expect(self.btn_yes_modal).to_be_visible(timeout=30000)
        self.btn_yes_modal.click()

        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(2000)

        # Verify Draft Completed
        expect(self.badge_draft_completed).to_be_visible(timeout=30000)

    def approve_deliverable(self, feedback: str = "Draft"):
        self._dismiss_annoying_popups()
        self.spinner.wait_for(state="hidden", timeout=30000)

        # Verify Draft đang Submitted
        expect(self.badge_deliverable_submitted).to_be_visible(timeout=30000)

        # Fill feedback
        expect(self.feedback_input).to_be_visible(timeout=30000)
        self.feedback_input.scroll_into_view_if_needed()
        self.feedback_input.fill(feedback)

        # Approve submission -> Yes
        expect(self.btn_approve_submission).to_be_enabled(timeout=30000)
        self.btn_approve_submission.click()

        expect(self.btn_yes_modal).to_be_visible(timeout=30000)
        self.btn_yes_modal.click()

        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.wait_for_timeout(2000)

        # Create Conversion Booking
        self.create_conversion_booking.click()
        self.spinner.wait_for(state="hidden", timeout=30000)

        # Verify Draft Completed
        expect(self.badge_deliverable_completed).to_be_visible(timeout=30000)

    def _dismiss_annoying_popups(self):
        close_btn = self.page.get_by_role("button", name=re.compile(r"^\s*Close\s*$", re.I)).first
        if close_btn.count() > 0:
            try:
                if close_btn.is_visible():
                    close_btn.click()
            except Exception:
                pass
