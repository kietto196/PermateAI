from pages.partner_interface.login_page import LoginPage
from data.accounts import PARTNER_ACCOUNT

def test_brand_login_success(page):
    login_page = LoginPage(page)

    # Step 1: Go to login
    login_page.goto()

    # Step 2: Login
    login_page.login(
        PARTNER_ACCOUNT["email"],
        PARTNER_ACCOUNT["password"]
    )

    # Step 3: Verify
    login_page.verify_login_success()

    print("✅ Brand login success - assured")
