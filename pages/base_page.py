from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, path: str = "/"):
        self.page.goto(path, wait_until="domcontentloaded", timeout=60000)