import time
from datetime import datetime
from pages.brand_interface.login_page import LoginPage
from pages.brand_interface.creator_program_page import CreatorProgramPage
from data.accounts import BRAND_ACCOUNT
from utils.offer_storage import save_offer_record


def test_create_creator_program_with_affiliate_task(
    page,
    social_platform="Instagram",
    content_type="Post"
):

    # Login
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(BRAND_ACCOUNT["email"], BRAND_ACCOUNT["password"])
    login_page.verify_login_success()

    # Create Program
    program_page = CreatorProgramPage(page)
    program_page.go_to_creator_programs()
    program_name = f"Program Affiliate {datetime.now().strftime('%d %b %Y %H:%M:%S')}"
    program_page.create_program_overview_and_save(
        program_name=program_name,
        external_program_id="1",
        vertical="Automotive",
        program_description="Hello",
        terms_conditions="Hello",
    )
    program_page.configure_control_settings()
    task_name = f"Task Affiliate {datetime.now().strftime('%d %b %Y %H:%M:%S')}"
    program_page.create_affiliate_task_overview(
        task_name=task_name,
        external_task_id="1",
        payout_type="CPA (Cost per Action)",
        payout_value="10000",
        bonus_value="1000",
        social_platform=social_platform,
        content_type=content_type,
        content_requirement="Hello",
    )
    task_id = program_page.configure_task()
    program_page.fill_default_url_with_task(task_id)
    offer_id = program_page.test_tracking_visit_page_and_back()
    # program_page.update_now_and_verify_and_submit(task_id)
    save_offer_record(offer_id=offer_id, task_id=task_id, type="Affiliate")



