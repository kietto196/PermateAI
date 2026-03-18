import json
from pathlib import Path

from pages.brand_interface.login_page import LoginPage
from pages.brand_interface.task_management_page import BrandTaskManagementPage
from data.accounts import BRAND_ACCOUNT

def test_brand_approve_deliverable(page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login(BRAND_ACCOUNT["email"], BRAND_ACCOUNT["password"])
    login_page.verify_login_success()

    task_page = BrandTaskManagementPage(page)

    project_root = Path(__file__).resolve().parents[2]
    json_path = project_root / "data" / "file" / "offer.json"
    assert json_path.exists(), "offer.json chưa tồn tại. Hãy tạo bằng flow brand trước."

    offers = json.loads(json_path.read_text(encoding="utf-8"))
    assert isinstance(offers, list) and offers, "offer.json must be a non-empty list"

    booking_items = [x for x in offers if str(x.get("type", "")).lower() == "booking"]
    assert booking_items, "Không có offer type=Booking trong offer.json"

    for item in booking_items:
        task_page.goto_task_management()
        task_id = str(item.get("task_id", "")).strip()
        if not task_id:
            continue

        task_page.open_task_detail_by_task_id(task_id, partner_name="Kiet Auto1")
        task_page.approve_deliverable(feedback="Deliverable")
