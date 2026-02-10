import re
from playwright.sync_api import Page, expect
from urllib.parse import urlparse, parse_qs

class PartnerRunCampaignPage:
    def __init__(self, page: Page):
        self.page = page

    def _clear_session(self):
        # clear cookie
        self.page.context.clear_cookies()

        # clear local/session storage (best-effort)
        try:
            self.page.evaluate("() => { localStorage.clear(); sessionStorage.clear(); }")
        except Exception:
            pass

    def run_fastlink_and_track(self, fastlink: str) -> str:
        self.page.goto(fastlink, wait_until="domcontentloaded")

        visit_page = self.page.locator("a", has_text=re.compile(r"^\s*Visit Page\s*$", re.I)).first
        expect(visit_page).to_be_visible(timeout=30000)
        self.page.wait_for_timeout(1000)
        self.page.wait_for_url(re.compile(r"pm_click_id="), timeout=30000)
        self.page.wait_for_load_state("domcontentloaded")
        url = self.page.url
        qs = parse_qs(urlparse(url).query)
        pm_click_id = (qs.get("pm_click_id") or [""])[0]

        visit_page.click()
        self.page.wait_for_timeout(2000)
        self._clear_session()

        return pm_click_id
