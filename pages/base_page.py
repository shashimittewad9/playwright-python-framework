from playwright.sync_api import Page, expect

from utils.logger import get_logger


class BasePage:
    """Shared actions for every page. Tests talk to page objects, never to raw locators."""

    path = "/"

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url.rstrip("/")
        self.log = get_logger(self.__class__.__name__)

    def open(self):
        self.log.info("Opening %s", self.path)
        self.page.goto(f"{self.base_url}{self.path}")
        return self

    def expect_url_contains(self, fragment: str):
        expect(self.page).to_have_url(f"{self.base_url}{fragment}")
