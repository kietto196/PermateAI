from tests.brand import test_create_creator_program_affiliate as affiliate_test
from tests.brand import test_create_creator_program_booking as booking_test
from tests.admin import test_admin_program as admin_test
from tests.partner import test_partner_program as partner_test
from tests.partner import test_partner_run_campaign as partner_run_campaign

from tests.partner import test_partner_task_draft
from tests.brand import test_brand_task_draft
from tests.partner import test_partner_task_deliverable
from tests.brand import test_brand_task_deliverable


from data.accounts import ADMIN_BASIC_AUTH


def run_in_new_browser(browser, test_func, **kwargs):
    context = browser.new_context()
    page = context.new_page()
    try:
        test_func(page, **kwargs)
    finally:
        context.close()

def run_in_new_context(browser, fn, *, http_credentials=None):
    context = browser.new_context(http_credentials=http_credentials)
    page = context.new_page()
    try:
        fn(page)
    finally:
        context.close()


def test_main_flow(browser):
    # run_in_new_browser(browser, affiliate_test.test_create_creator_program_with_affiliate_task)
    # run_in_new_browser(browser, affiliate_test.test_create_creator_program_with_affiliate_task)
    run_in_new_browser(
        browser,
        booking_test.test_create_creator_program_with_booking_task,
        social_platform="Facebook",
        content_type="Video/ Reels"
    )
    run_in_new_browser(
        browser,
        booking_test.test_create_creator_program_with_booking_task,
        social_platform="Instagram",
        content_type="Post"
    )
    run_in_new_browser(
        browser,
        booking_test.test_create_creator_program_with_booking_task,
        social_platform="Tiktok",
        content_type="Video"
    )
    run_in_new_browser(
        browser,
        booking_test.test_create_creator_program_with_booking_task,
        social_platform="Youtube",
        content_type="Video"
    )

    run_in_new_context(
        browser,
        admin_test.test_admin_program,
        http_credentials={
            "username": ADMIN_BASIC_AUTH["username"],
            "password": ADMIN_BASIC_AUTH["password"],
        },
    )

    run_in_new_browser(browser, partner_test.test_partner_program)

    # run_in_new_browser(browser, partner_run_campaign.test_partner_run_campaign)

    run_in_new_browser(browser, test_partner_task_draft.test_partner_submit_task)
    run_in_new_browser(browser, test_brand_task_draft.test_brand_approve_draft)
    run_in_new_browser(browser, test_partner_task_deliverable.test_partner_submit_task_deliverable)
    run_in_new_browser(browser, test_brand_task_deliverable.test_brand_approve_deliverable)



