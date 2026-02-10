from playwright.sync_api import Playwright

def pytest_configure(config):
    config.base_url = "https://qa.permate.com"

def pytest_addoption(parser):
    parser.addoption(
        "--headed", action="store_true", default=False, help="Run tests in headed mode"
    )
