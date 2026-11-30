import re
from playwright.sync_api import Page, expect


def test_page_title(page: Page, fb_login):
    expect(page).to_have_title(re.compile("Facebook", re.IGNORECASE))


def test_login_form_is_visible(fb_login):
    expect(fb_login.email_input).to_be_visible()
    expect(fb_login.password_input).to_be_visible()
    expect(fb_login.login_button).to_be_visible()

def test_fake_login_does_not_enter(page: Page, fb_login):
    fb_login.login("fake.user@example.com", "not_a_real_password")
    page.wait_for_load_state("domcontentloaded")
    # A fake account must never reach the home feed
    expect(page).not_to_have_url(re.compile(r"/home"))
    expect(page.get_by_text("Log in to Facebook").or_(page.get_by_text("Log into Facebook"))).to_be_visible()