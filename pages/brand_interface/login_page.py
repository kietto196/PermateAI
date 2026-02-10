import re
from playwright.sync_api import Page, expect

class LoginPage:
    def __init__(self, page: Page):
        self.page = page

        # Locators
        self.email_input = page.locator("input[type='text']")
        self.password_input = page.locator("input[type='password']")
        self.login_button = page.get_by_role("button", name="Đăng nhập")

    def goto(self):
        self.page.goto("https://qa.permate.com/auth/login")

    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()

    def verify_login_success(self):
        expect(self.page).not_to_have_url(re.compile(r"/auth/login"), timeout=20000)
        expect(self.page.locator("#txt-screen-title")).to_have_text(re.compile(r"Dashboard", re.I), timeout=20000)
