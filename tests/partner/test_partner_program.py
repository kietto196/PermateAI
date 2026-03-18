import json
from pathlib import Path

from data.accounts import PARTNER_ACCOUNT
from pages.partner_interface.creator_program_page import PartnerProgramPage
from pages.partner_interface.login_page import LoginPage
from utils.offer_storage import update_fastlink_for_offer


def test_partner_program(page):
    # Login
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(PARTNER_ACCOUNT["email"], PARTNER_ACCOUNT["password"])
    login_page.verify_login_success()

    partner_program = PartnerProgramPage(page)
    partner_program.go_marketplace()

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

        partner_program.open_task_detail(task_id)
        partner_program.apply_and_create_contract_if_needed()

        if offer_type == "booking":
            continue

        fastlink = partner_program.generate_and_get_fastlink()
        update_fastlink_for_offer(offer_id=offer_id, fastlink=fastlink)

