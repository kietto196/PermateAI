from pages.admin_interface.login_page import AdminLoginPage
from data.accounts import ADMIN_ACCOUNT

def test_admin_login(admin_page):
    admin_login_page = AdminLoginPage(admin_page)

    admin_login_page.goto()
    admin_login_page.login(
        ADMIN_ACCOUNT["email"],
        ADMIN_ACCOUNT["password"]
    )
    admin_login_page.verify_pass_sign_in()
