# utils/offer_storage.py
import json
from pathlib import Path
from datetime import datetime
from typing import Optional, List, Dict, Any


def _get_offer_file_path() -> Path:

    project_root = Path(__file__).resolve().parents[1]
    return project_root / "data" / "file" / "offer.json"


def _read_json_list(file_path: Path) -> List[Dict[str, Any]]:
    if not file_path.exists():
        return []

    try:
        data = json.loads(file_path.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except json.JSONDecodeError:
        return []


def save_offer_record(offer_id: str, task_id: str, type: str, fastlink: Optional[str] = None) -> Path:
    """
    Append 1 record mới vào data/file/offer.json
    Record: offer_id, task_id, created_at, fastlink (optional)
    """
    file_path = _get_offer_file_path()
    file_path.parent.mkdir(parents=True, exist_ok=True)

    record = {
        "offer_id": str(offer_id),
        "task_id": str(task_id),
        "type": str(type),
        "created_at": datetime.utcnow().isoformat(),
    }
    if fastlink is not None:
        record["fastlink"] = str(fastlink)

    data = _read_json_list(file_path)
    data.append(record)

    file_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"[offer_storage] Saved to: {file_path}")
    return file_path


def update_fastlink_for_offer(offer_id: str, fastlink: str) -> Path:
    """
    Update fastlink cho offer_id đã có trong offer.json.
    - Nếu tìm thấy: update vào record mới nhất của offer_id
    - Nếu không tìm thấy: append record mới chỉ có offer_id + fastlink
    """
    file_path = _get_offer_file_path()
    file_path.parent.mkdir(parents=True, exist_ok=True)

    data = _read_json_list(file_path)

    # tìm record mới nhất theo offer_id (duyệt ngược)
    idx = next((i for i in range(len(data) - 1, -1, -1) if str(data[i].get("offer_id")) == str(offer_id)), None)

    data[idx]["fastlink"] = str(fastlink)
    data[idx]["updated_at"] = datetime.utcnow().isoformat()

    file_path.write_text(
        json.dumps(data, indent=2, ensure_ascii=False),
        encoding="utf-8",
    )

    print(f"[offer_storage] Updated fastlink for offer_id={offer_id} -> {file_path}")
    return file_path

def update_pm_click_id_for_offer(offer_id: str, pm_click_id: str):
    project_root = Path(__file__).resolve().parents[1]
    file_path = project_root / "data" / "file" / "offer.json"

    file_path.parent.mkdir(parents=True, exist_ok=True)
    if not file_path.exists():
        raise AssertionError(f"offer.json not found: {file_path}")

    data = json.loads(file_path.read_text(encoding="utf-8"))
    if not isinstance(data, list):
        raise AssertionError("offer.json must be a list")

    offer_id = str(offer_id).strip()
    updated = False

    for item in data:
        if str(item.get("offer_id", "")).strip() == offer_id:
            item["pm_click_id"] = str(pm_click_id).strip()
            updated = True
            break

    if not updated:
        # nếu muốn: auto append record mới khi không tìm thấy
        data.append({"offer_id": offer_id, "pm_click_id": str(pm_click_id).strip()})

    file_path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")