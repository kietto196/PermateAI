import re
from playwright.sync_api import Page, expect


class AdminCreatorProgramPage:
    def __init__(self, page: Page):
        self.page = page

        self.heading_offer_details = page.get_by_role("heading", name=re.compile(r"offer details", re.I))
        self.btn_approve = page.get_by_role("link", name=re.compile(r"^approve$", re.I))
        self.txt_approve_confirm = page.get_by_text(
            re.compile(r"you want to approve this creator program", re.I)
        )

    def goto_offer_details(self, advertiser_id: str, offer_id: str):
        self.page.goto(f"https://admin.qa.permate.com/advertiser/advertiser/{advertiser_id}/offers/{offer_id}")

    def wait_offer_details_loaded(self):
        expect(self.heading_offer_details).to_be_visible(timeout=30000)

    def approve_offer(self, wait_after_ms: int = 2000):
        self.btn_approve.click()
        expect(self.txt_approve_confirm).to_be_visible(timeout=15000)
        yes_btn = self.txt_approve_confirm.locator(
            "xpath=ancestor-or-self::*[self::div or self::section or self::form][1]//button[normalize-space()='Yes']"
        )

        if yes_btn.count() == 0:
            yes_btn = self.page.get_by_role("button", name=re.compile(r"^yes$", re.I)).filter(has_text=re.compile(r"yes", re.I)).first

        yes_btn.click()
        self.page.wait_for_load_state("networkidle")
        self.page.wait_for_timeout(wait_after_ms)
