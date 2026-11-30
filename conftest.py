import pytest
from playwright.sync_api import Page
from pages.facebook_login_page import FacebookLoginPage


@pytest.fixture
def fb_login(page: Page) -> FacebookLoginPage:
    lp = FacebookLoginPage(page)
    lp.open()
    return lp
