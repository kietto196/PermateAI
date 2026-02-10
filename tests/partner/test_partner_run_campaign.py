import json
from pathlib import Path
from pages.partner_interface.run_campaign_page import PartnerRunCampaignPage
from utils.offer_storage import update_pm_click_id_for_offer



def test_partner_run_campaign(page):
    runner = PartnerRunCampaignPage(page)

    # Load offer.json
    project_root = Path(__file__).resolve().parents[2]
    json_path = project_root / "data" / "file" / "offer.json"
    assert json_path.exists(), f"offer.json not found: {json_path}"

    offers = json.loads(json_path.read_text(encoding="utf-8"))
    assert isinstance(offers, list) and offers, "offer.json must be a non-empty list"

    for item in offers:
        if str(item.get("type", "")).strip().lower() != "affiliate":
            continue

        offer_id = str(item["offer_id"]).strip()
        fastlink = str(item.get("fastlink", "")).strip()
        if not fastlink:
            continue

        pm_click_id = runner.run_fastlink_and_track(fastlink)
        update_pm_click_id_for_offer(offer_id=offer_id, pm_click_id=pm_click_id)


