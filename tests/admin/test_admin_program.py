import json
from pathlib import Path

from data.accounts import ADMIN_ACCOUNT
from pages.admin_interface.login_page import AdminLoginPage
from pages.admin_interface.creator_program_page import AdminCreatorProgramPage


def test_admin_program(admin_page):
    # 1) Login admin
    login_page = AdminLoginPage(admin_page)
    login_page.goto()
    login_page.login(ADMIN_ACCOUNT["email"], ADMIN_ACCOUNT["password"])

    # 2) Read offer.json
    project_root = Path(__file__).resolve().parents[2]
    json_path = project_root / "data" / "file" / "offer.json"
    offers = json.loads(json_path.read_text(encoding="utf-8"))

    assert isinstance(offers, list) and offers, "offer.json must be a non-empty list"

    # 3) Loop approve offer
    program_page = AdminCreatorProgramPage(admin_page)

    for item in offers:
        offer_id = item.get("offer_id")
        assert offer_id, f"Missing offer_id in item: {item}"

        program_page.goto_offer_details(advertiser_id="2002", offer_id=offer_id)
        program_page.wait_offer_details_loaded()
        program_page.approve_offer(wait_after_ms=3000)
