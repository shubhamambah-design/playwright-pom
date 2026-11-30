import allure
from playwright.sync_api import Page
from pages.base_page import BasePage


class FacebookLoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.email_input = page.get_by_role("textbox", name="Email address or mobile number")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.login_button = page.get_by_role("button", name="Log in")

    @allure.step("Log in with email: {email}")
    def login(self, email: str, password: str):
        self.email_input.fill(email)
        self.password_input.fill(password)
        self.login_button.click()