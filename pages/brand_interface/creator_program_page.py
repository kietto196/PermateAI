# pages/brand_interface/creator_program_page.py
import re
from pathlib import Path
from playwright.sync_api import Page, expect


class CreatorProgramPage:
    def __init__(self, page: Page):
        self.page = page

        self.spinner = self.page.locator("//div[@class='sk-circle']")
        self.tab_offers = page.locator('a[data-target="offers"]')
        self.menu_creator_programs = page.locator('#offers').get_by_role("link", name="Creator Programs")
        self.btn_create_program = page.get_by_role("button", name=re.compile(r"Create program", re.I))

        # ========== Tab Overview ==========
        self.program_name_input = page.get_by_placeholder("Enter program name")
        self.external_program_id_input = page.get_by_placeholder("Enter external program ID")
        self.vertical_button = page.get_by_role("button", name=re.compile(r"Select vertical|Automotive", re.I))
        self.vertical_option = lambda option_name: self.page.get_by_text(option_name, exact=True)
        self.cover_image_input = page.locator('input[type="file"]').nth(0)
        self.attachment_input = page.locator('input[type="file"]').nth(1)  # nếu sau này cần
        self.rich_text_editors = lambda: self.page.locator(
            '[contenteditable="true"][aria-label="Rich Text Editor, main"]'
        )
        self.overview_next_button = page.get_by_role("button", name=re.compile(r"Next", re.I))

        # ===== Control tab =====
        self.control_checkboxes = page.locator('input[type="checkbox"][aria-label="Check box"]')
        self.task_settings_checkbox = self.control_checkboxes.nth(1)
        self.program_access_checkbox = self.control_checkboxes.nth(2)
        self.flexible_timeline_radio = page.get_by_text("Flexible timeline", exact=True).locator(
            'xpath=preceding::input[@type="radio"][1]'
        )
        self.required_draft_radio = page.get_by_text("Required draft", exact=True).locator(
            'xpath=preceding::input[@type="radio"][1]'
        )
        self.public_program_radio = page.get_by_text("Public program", exact=True).locator(
            'xpath=preceding::input[@type="radio"][1]'
        )
        self.auto_approve_radio = page.get_by_text("Auto-approve", exact=True).locator(
            'xpath=preceding::input[@type="radio"][1]'
        )

        # ========== Tab Task ==========
        self.btn_create_task = page.get_by_role("button", name=re.compile(r"Create", re.I))
        self.option_affiliate = page.get_by_role("menuitem").filter(
            has_text=re.compile(r"^\s*Affiliate\s*$", re.I)
        ).first
        self.option_booking = page.get_by_role("menuitem").filter(
            has_text=re.compile(r"^\s*Booking\s*$", re.I)
        ).first
        self.task_name_input = page.get_by_placeholder("Enter task name")
        self.external_task_id_input = page.get_by_placeholder("Enter external task ID")

        self.payout_type_affiliate_button = page.get_by_role(
            "button", name=re.compile(r"Select Payout Type", re.I)
        )
        self.payout_type_affiliate_option = lambda option_name: self.page.get_by_text(
            option_name, exact=True
        )
        self.payout_value_affiliate_input = page.get_by_placeholder("Enter payout")
        self.bonus_value_affiliate_input = page.get_by_placeholder("Enter Bonus")

        self.payout_type_affiliate_button = page.get_by_role(
            "button", name=re.compile(r"Select Payout Type", re.I)
        )
        self.payout_type_affiliate_option = lambda option_name: self.page.get_by_text(
            option_name, exact=True
        )
        self.payout_value_affiliate_input = page.get_by_placeholder("Enter payout")
        self.payout_value_booking_input = page.get_by_placeholder("Enter payout value")

        self.social_platform_button = page.get_by_role(
            "button", name=re.compile(r"Facebook|Instagram|Tiktok|Youtube", re.I)
        )
        self.social_platform_option = lambda option_name: self.page.locator(
            f"//span[@class='text text-limit word-break-all limit'][normalize-space()='{option_name}']"
        )
        self.social_type_button = self.page.locator("xpath=//div[normalize-space()='Content type']/following-sibling::div[1]")
        self.social_type_option = lambda option_name: self.page.locator(
            f"//span[@class='text text-limit word-break-all limit'][normalize-space()='{option_name}']"
        )

        self.content_type_button = page.get_by_role(
            "button", name=re.compile(r"Shorts|Video", re.I)
        )
        self.content_type_option = lambda option_name: self.page.get_by_text(
            option_name, exact=True
        )
        self.task_description_input = page.locator('[contenteditable="true"]').nth(0)
        self.participation_requirement_input = page.locator('[contenteditable="true"]').nth(1)
        self.task_next_button = page.get_by_role("button", name=re.compile(r"Next", re.I))
        self.save_task_button_affiliate = page.get_by_role("button", name=re.compile(r"Save", re.I))
        self.save_task_button_booking = self.page.get_by_role(
            "button",
            name="Cancel"
        ).locator(
            "xpath=following-sibling::button[.//text()[normalize-space()='Save']]"
        )

        # ========== Tab Default URL ==========
        self.default_url_input = page.get_by_placeholder("Enter default URL")
        self.btn_test_tracking = page.get_by_role("button", name=re.compile(r"^Test tracking$", re.I))
        self.btn_update_now = page.get_by_role("button", name=re.compile(r"^Update now$", re.I))
        self.btn_save_tracking = page.get_by_role("button", name=re.compile(r"^Save$", re.I))
        self.submit_button = page.get_by_role("button", name="Submit")

    # ------------------------------------------------------------------------
    # Func
    def go_to_creator_programs(self):
        self.page.wait_for_load_state("domcontentloaded")
        self.page.goto("https://brand.qa.permate.com/offers/creator-program")
        expect(self.page).to_have_url(re.compile(r"/offers/creator-program"))

    def start_create_program(self):
        self.btn_create_program.click()
        expect(self.page).to_have_url(re.compile(r"/offers/creator-program/add"))

    def fill_overview(self, program_name: str, external_id: str, vertical: str,
                      description: str, terms: str):
        self.program_name_input.fill(program_name)
        self.external_program_id_input.fill(external_id)
        self.vertical_button.click()
        self.vertical_option(vertical).click()
        image_path = Path(
            "/Users/hoangkiet/PycharmProjects/PermateAI/data/image/Program1.jpg"
        )
        assert image_path.exists(), f"Image not found: {image_path}"
        self.cover_image_input.set_input_files(str(image_path))
        editors = self.rich_text_editors()
        expect(editors).to_have_count(2, timeout=10000)
        editors.nth(0).scroll_into_view_if_needed()
        self.page.wait_for_timeout(500)
        editors.nth(0).click()
        self.page.wait_for_timeout(500)
        self.page.keyboard.type(description)
        editors.nth(1).scroll_into_view_if_needed()
        editors.nth(1).click()
        self.page.keyboard.type(terms)
        self.overview_next_button.click()

    def configure_control_settings(self):
        expect(self.control_checkboxes).to_have_count(5, timeout=20000)
        self.page.wait_for_timeout(500)
        self.task_settings_checkbox.scroll_into_view_if_needed()
        if not self.task_settings_checkbox.is_checked():
            self.task_settings_checkbox.click(force=True)
            expect(self.task_settings_checkbox).to_be_checked(timeout=10000)
        self.page.wait_for_timeout(500)
        expect(self.flexible_timeline_radio).to_be_visible(timeout=15000)
        self.flexible_timeline_radio.click(force=True)
        expect(self.required_draft_radio).to_be_visible(timeout=15000)
        self.required_draft_radio.click(force=True)
        self.page.wait_for_timeout(500)
        self.program_access_checkbox.scroll_into_view_if_needed()
        if not self.program_access_checkbox.is_checked():
            self.program_access_checkbox.click(force=True)
            expect(self.program_access_checkbox).to_be_checked(timeout=10000)
        self.page.wait_for_timeout(500)
        expect(self.public_program_radio).to_be_visible(timeout=15000)
        self.public_program_radio.click(force=True)
        expect(self.auto_approve_radio).to_be_visible(timeout=15000)
        self.auto_approve_radio.click(force=True)
        self.overview_next_button.click()

    def create_affiliate_task(self, task_name: str, external_id: str,
                              payout_type: str, payout_value: str, bonus_value: str,
                              social_platform: str, content_type: str, content_requirement: str):
        self.page.get_by_text("Create tasks with specific requirements", exact=False).wait_for(timeout=15000)
        self.btn_create_task.click()
        self.option_affiliate.click()
        self.task_name_input.fill(task_name)
        self.external_task_id_input.fill(external_id)
        image_path = Path(
            "/Users/hoangkiet/PycharmProjects/PermateAI/data/image/Task.jpg"
        )
        assert image_path.exists(), f"Image not found: {image_path}"
        self.cover_image_input.set_input_files(str(image_path))
        self.payout_type_affiliate_button.click()
        self.payout_type_affiliate_option(payout_type).click()
        self.payout_value_affiliate_input.fill(payout_value)
        self.bonus_value_affiliate_input.fill(bonus_value)

        self.social_platform_button.click()
        self.social_platform_option(social_platform).click()
        self.page.wait_for_timeout(1000)
        self.social_type_button.click()
        self.social_type_option(content_type).click()

        self.task_description_input.fill(content_requirement)
        self.participation_requirement_input.fill(content_requirement)
        self.task_next_button.click()
        expect(self.save_task_button_affiliate).to_be_visible(timeout=15000)
        self.page.wait_for_timeout(1000)
        self.save_task_button_affiliate.click()

    def create_booking_task(
            self,
            task_name: str,
            external_id: str,
            payment_plan: str,
            payout_value: str,
            social_platform: str,
            content_type: str,
            content_requirement: str,
    ):
        self.page.get_by_text("Create tasks with specific requirements", exact=False).wait_for(timeout=15000)
        self.btn_create_task.click()
        self.option_booking.click()
        self.task_name_input.fill(task_name)
        self.external_task_id_input.fill(external_id)

        image_path = Path("/Users/hoangkiet/PycharmProjects/PermateAI/data/image/Task2.jpg")
        assert image_path.exists(), f"Image not found: {image_path}"
        self.cover_image_input.set_input_files(str(image_path))

        self.payout_value_booking_input.fill(payout_value)
        self.social_platform_button.click()
        self.social_platform_option(social_platform).click()
        self.page.wait_for_timeout(1000)
        self.social_type_button.click()
        self.social_type_option(content_type).click()
        self.task_description_input.fill(content_requirement)
        self.participation_requirement_input.fill(content_requirement)
        expect(self.save_task_button_booking).to_be_visible(timeout=15000)
        self.page.wait_for_timeout(1000)
        self.save_task_button_booking.click()

    def configure_task(self):
        task_header = self.page.get_by_text(re.compile(r"^\d+\s*-\s*.+$")).first
        expect(task_header).to_be_visible(timeout=30000)
        header = task_header.inner_text()
        task_id = header.split("-")[0].strip()
        return task_id

    def configure_program(self):
        self.page.wait_for_timeout(2000)
        expect(self.btn_save_tracking).to_be_enabled(timeout=20000)
        self.btn_save_tracking.click()
        self.submit_button.click()
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_timeout(2000)
        program_id = self.page.locator(
            "(//th[normalize-space()='Program ID']/ancestor::table//td[2][1])[1]"
        ).inner_text()
        return program_id

    def create_program_overview_and_save(self, program_name, external_program_id, vertical,
                                         program_description, terms_conditions):
        self.start_create_program()
        self.fill_overview(program_name, external_program_id, vertical,
                           program_description, terms_conditions)

    def create_affiliate_task_overview(self, task_name, external_task_id,
                                       payout_type, payout_value, bonus_value,
                                       social_platform, content_type, content_requirement):
        self.create_affiliate_task(task_name, external_task_id,
                                   payout_type, payout_value, bonus_value,
                                   social_platform, content_type, content_requirement)

    def create_booking_task_overview(
            self, task_name,
            external_task_id,
            payment_plan,
            payout_value,
            social_platform,
            content_type,
            content_requirement,
    ):
        self.create_booking_task(
            task_name,
            external_task_id,
            payment_plan,
            payout_value,
            social_platform,
            content_type,
            content_requirement,
        )

    def fill_default_url_with_task(self, task_id: str):
        self.task_next_button.click()
        url_value = (
            "https://permate-dev-offer.s3.ap-southeast-1.amazonaws.com/full-flow-auto/"
            "ProgramAuto/ProgramVisitAuto.html?offer_id={{offer_id}}&event_id={}"
        ).format(task_id)
        self.default_url_input.scroll_into_view_if_needed()
        self.default_url_input.fill(url_value)

    def test_tracking_visit_page_and_back(self) -> str:
        with self.page.context.expect_page() as new_page_info:
            self.btn_test_tracking.click()
        new_page = new_page_info.value
        new_page.wait_for_load_state("domcontentloaded")
        visit_page = new_page.locator("a", has_text="Visit Page")
        expect(visit_page).to_be_visible(timeout=20000)
        new_page.wait_for_timeout(2000)
        href = visit_page.get_attribute("href") or ""
        offer_id = re.search(r"offer_id=(\d+)", href).group(1)
        visit_page.click()
        new_page.wait_for_timeout(2000)
        new_page.close()
        self.page.bring_to_front()
        return offer_id

    def update_now_and_verify_and_submit(self, task_id: str):
        self.btn_update_now.click()
        self.page.wait_for_timeout(1000)
        # 1) Tracking script: Landing page Pass + Tracking method Pass
        expect(self.page.get_by_text("Landing page:", exact=False)).to_be_visible(timeout=30000)
        expect(self.page.get_by_text("Tracking method:", exact=False)).to_be_visible(timeout=30000)
        # 2) Click tracking: có Click UUID + Click time
        expect(self.page.get_by_text("Click UUID:", exact=False)).to_be_visible(timeout=30000)
        expect(self.page.get_by_text("Click time:", exact=False)).to_be_visible(timeout=30000)
        # 3) Conversion tracking: Task ID đúng + có Conversion ID + Postback time
        expect(self.page.get_by_text("Task ID:", exact=False)).to_be_visible(timeout=30000)
        expect(self.page.get_by_text(re.compile(rf"\b{re.escape(str(task_id))}\b"))).to_be_visible(timeout=30000)
        expect(self.page.get_by_text("Conversion ID:", exact=False)).to_be_visible(timeout=30000)
        expect(self.page.get_by_text("Postback time:", exact=False)).to_be_visible(timeout=30000)

        expect(self.btn_save_tracking).to_be_enabled(timeout=20000)
        self.btn_save_tracking.click()
        self.submit_button.click()
        self.page.wait_for_load_state("domcontentloaded")
        self.page.wait_for_timeout(2000)

    def open_program_by_id(self, offer_id: str):
        self.page.wait_for_load_state("domcontentloaded")
        self.spinner.wait_for(state="hidden", timeout=30000)
        row = self.page.locator("table tr").filter(
            has=self.page.locator(f"text={offer_id}")
        )
        self.spinner.wait_for(state="hidden", timeout=30000)
        row.locator("td").nth(2).locator("span").click()

    def click_tracking_tab(self):
        self.spinner.wait_for(state="hidden", timeout=30000)
        self.page.get_by_text("Tracking").click()
