import re
from playwright.sync_api import Page, expect

class AdminLoginPage:
    def __init__(self, page: Page):
        self.page = page

        # Locators (login UI trong app - nếu có)
        self.email_input = page.locator("input[type='text']").first
        self.password_input = page.locator("input[type='password']").first
        self.login_button = page.get_by_role("button", name=re.compile(r"log in|sign in", re.I))

    def goto(self):
        self.page.goto("https://admin.qa.permate.com/")

    def login(self, email: str, password: str):
        if self.email_input.is_visible(timeout=5000):
            self.email_input.fill(email)
            self.password_input.fill(password)
            self.login_button.click()

    def verify_pass_sign_in(self):
        expect(self.page).not_to_have_url(
            re.compile(r"/auth|/login|sign", re.I),
            timeout=20000
        )
