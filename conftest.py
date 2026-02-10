import pytest
from data.accounts import ADMIN_BASIC_AUTH

@pytest.fixture
def context(browser):
    context = browser.new_context(
        viewport=None,
        screen={"width": 1920, "height": 1080}
    )
    yield context
    context.close()

@pytest.fixture
def admin_page(browser):
    context = browser.new_context(
        http_credentials={
            "username": ADMIN_BASIC_AUTH["username"],
            "password": ADMIN_BASIC_AUTH["password"],
        }
    )
    page = context.new_page()
    yield page
    context.close()