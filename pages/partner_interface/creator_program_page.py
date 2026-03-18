import re
from playwright.sync_api import Page, expect


class PartnerProgramPage:
    def __init__(self, page: Page):
        self.page = page

        self.spinner = self.page.locator("//div[@class='sk-circle']")
        self.banner_close = page.locator("(//div[contains(concat(' ', normalize-space(@class), ' '), ' button-close ')])[2]")

        # Program detail
        self.btn_apply = page.get_by_role("button", name=re.compile(r"^Apply$", re.I))
        self.btn_get_link = page.get_by_role("button", name=re.compile(r"^Get link$", re.I))

        # Modal: Create contract
        self.modal_create_contract = page.locator(
            "text=Create contract"
        ).locator("xpath=ancestor::*[self::div or self::section][1]")
        self.btn_create_contract = self.page.locator(
            "//button[normalize-space()='Create']"
        )

        self.btn_select_promotion = page.locator('button:has-text("Select promotion")')
        self.dropdown_promotion_input = page.locator("//input[@name='dropdown-0']")

        # Modal confirm Yes/No
        self.modal_confirm = page.get_by_role("dialog").filter(has_text=re.compile(r"Create contract", re.I))
        self.btn_yes = self.modal_confirm.get_by_role("button", name=re.compile(r"^Create$", re.I))

        # Modal: Fast Link
        self.modal_fastlink = page.locator("div").filter(
            has_text=re.compile(r"\bFast link\b", re.I)
        ).filter(
            has=page.get_by_role("button", name=re.compile(r"^Generate$", re.I))
        ).first
        self.btn_generate = self.modal_fastlink.get_by_role(
            "button", name=re.compile(r"^Generate$", re.I)
        ).first
        self.fastlink_value_text = self.page.locator(
            "xpath=//*[normalize-space()='Fast link']/following::p[contains(normalize-space(.),'https://')][1]"
        )

    def go_marketplace(self):
        self.page.goto("https://partner.qa.permate.com/market/featured")
        self.page.wait_for_load_state("domcontentloaded")
        # ==== Close Banner
        try:
            self.banner_close.wait_for(state="visible", timeout=2000)
            self.banner_close.click()
        except:
            pass

    def open_offer_detail(self, offer_id: str):
        url = f"https://partner.qa.permate.com/market/creator/{offer_id}"
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")

    def open_task_detail(self, task_id: str):
        url = f"https://partner.qa.permate.com/market/task/{task_id}"
        self.page.goto(url)
        self.page.wait_for_load_state("domcontentloaded")

    def apply_and_create_contract_if_needed(self):
        self.btn_apply.wait_for(state="visible", timeout=30000)
        if self.btn_apply.is_visible():
            self.btn_apply.click()
            expect(self.modal_create_contract).to_be_visible(timeout=20000)

            self.btn_select_promotion.click()
            self.dropdown_promotion_input.click()
            expect(self.btn_create_contract).to_be_enabled(timeout=20000)
            self.btn_create_contract.click()

            expect(self.modal_confirm).to_be_visible(timeout=20000)
            expect(self.btn_yes).to_be_enabled(timeout=20000)
            self.btn_yes.click()
            self.spinner.wait_for(state="hidden", timeout=30000)
            self.page.wait_for_timeout(1000)

    def generate_and_get_fastlink(self) -> str:
        expect(self.btn_get_link).to_be_visible(timeout=60000)
        self.btn_get_link.click()
        expect(self.modal_fastlink).to_be_visible(timeout=20000)
        expect(self.btn_generate).to_be_enabled(timeout=20000)
        self.btn_generate.click()
        self.spinner.wait_for(state="hidden", timeout=30000)
        expect(self.fastlink_value_text).to_be_visible(timeout=20000)
        return self.fastlink_value_text.inner_text().strip()


