import re
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.email_input = page.locator("input[type='text']")
        self.password_input = page.locator("input[type='password']")
        self.login_button = page.get_by_role("button", name="Đăng nhập")
        self.lucky_close = self.page.locator("button.btn-lucky-draw-close")
        self.spinner = self.page.locator("//div[@class='sk-circle']")
        self.dashboard_title = self.page.locator("p.title-breadcrumb").filter(has_text="Dashboard")

    def goto(self):
        self.page.goto("https://qa.permate.com/auth/login")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def verify_login_success(self):
        expect(self.page).not_to_have_url(re.compile(r"/auth/login"), timeout=20000)
        self.spinner.wait_for(state="hidden", timeout=30000)
        # ==== Close Lucky draw / banner nếu có ====
        try:
            self.lucky_close.wait_for(state="visible", timeout=2000)
            self.lucky_close.click()
        except:
            pass
        expect(self.dashboard_title).to_be_visible(timeout=20000)



