import json
from pathlib import Path
from pages.brand_interface.login_page import LoginPage
from pages.brand_interface.creator_program_page import CreatorProgramPage
from data.accounts import BRAND_ACCOUNT
from utils.offer_storage import save_offer_record


def test_create_creator_program_with_affiliate_verify(page):

    # Login
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(BRAND_ACCOUNT["email"], BRAND_ACCOUNT["password"])
    login_page.verify_login_success()

    # Create Program
    program_page = CreatorProgramPage(page)
    program_page.go_to_creator_programs()

    # Load offer.json
    project_root = Path(__file__).resolve().parents[2]
    json_path = project_root / "data" / "file" / "offer.json"
    offers = json.loads(json_path.read_text(encoding="utf-8"))
    assert isinstance(offers, list) and offers, "offer.json must be a non-empty list"

    for item in offers:
        offer_id = str(item.get("offer_id", "")).strip()
        task_id = str(item.get("task_id", "")).strip()
        offer_type = str(item.get("type", "")).strip().lower()  # "affiliate" | "booking"

        if not offer_id:
            continue

        if offer_type == "booking":
            continue

        program_page.open_program_by_id(offer_id)
        program_page.click_tracking_tab()
        program_page.update_now_and_verify_and_submit(task_id)





