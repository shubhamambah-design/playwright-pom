import allure
import pytest
from playwright.sync_api import Page
from pages.facebook_login_page import FacebookLoginPage


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {
        **browser_context_args,
        "locale": "en-US",
    }


@pytest.fixture
def fb_login(page: Page) -> FacebookLoginPage:
    lp = FacebookLoginPage(page)
    lp.open()
    return lp


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        page = item.funcargs.get("page")
        if page:
            allure.attach(
                page.screenshot(full_page=True),
                name="failure_screenshot",
                attachment_type=allure.attachment_type.PNG,
            )