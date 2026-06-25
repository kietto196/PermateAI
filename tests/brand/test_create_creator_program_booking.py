import time
from datetime import datetime
from pages.brand_interface.login_page import LoginPage
from pages.brand_interface.creator_program_page import CreatorProgramPage
from data.accounts import BRAND_ACCOUNT
from utils.offer_storage import save_offer_record


def test_create_creator_program_with_booking_task(
    page,
    social_platform="Tiktok",
    content_type="Video"
):

    # Login
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(BRAND_ACCOUNT["email"], BRAND_ACCOUNT["password"])
    login_page.verify_login_success()

    # Create Program
    program_page = CreatorProgramPage(page)
    program_page.go_to_creator_programs()
    program_name = f"Program Booking {datetime.now().strftime('%d %b %Y %H:%M:%S')}"
    program_page.create_program_overview_and_save(
        program_name=program_name,
        external_program_id="1",
        vertical="Automotive",
        program_description="Hello",
        terms_conditions="Hello",
    )
    program_page.configure_control_settings()
    task_name = f"Task Booking {datetime.now().strftime('%d %b %Y %H:%M:%S')}"
    program_page.create_booking_task_overview(
        task_name=task_name,
        external_task_id="1",
        payment_plan="Full payment",
        payout_value="10000",
        social_platform=social_platform,
        content_type=content_type,
        content_requirement="Hello",
    )
    task_id = program_page.configure_task()
    offer_id = program_page.configure_program()
    save_offer_record(offer_id=offer_id, task_id=task_id, type="Booking")



