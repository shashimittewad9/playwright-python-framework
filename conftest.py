"""Shared fixtures: settings, page objects, a logged-in session reused across tests,
an API client, and screenshots attached to Allure on failure."""

from pathlib import Path

import allure
import pytest
from playwright.sync_api import Playwright

from config.settings import Settings, load_settings
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.api_client import BookingClient
from utils.data_loader import load_json

AUTH_DIR = Path(".auth")


@pytest.fixture(scope="session")
def settings() -> Settings:
    return load_settings()


@pytest.fixture(scope="session")
def users():
    return load_json("users.json")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args, settings):
    return {**browser_context_args, "viewport": {"width": 1366, "height": 768}}


@pytest.fixture(scope="session")
def auth_state(browser, settings, users, worker_id) -> Path:
    """Log in once per worker and save the session, so UI tests skip the login screen."""
    AUTH_DIR.mkdir(exist_ok=True)
    state = AUTH_DIR / f"standard_{worker_id}.json"
    context = browser.new_context()
    page = context.new_page()
    login = LoginPage(page, settings.base_url).open()
    login.login(users["standard"]["username"], users["standard"]["password"])
    InventoryPage(page, settings.base_url).expect_loaded()
    context.storage_state(path=state)
    context.close()
    return state


@pytest.fixture
def logged_in_page(browser, auth_state, settings):
    context = browser.new_context(storage_state=auth_state)
    page = context.new_page()
    page.set_default_timeout(settings.default_timeout_ms)
    page.goto(f"{settings.base_url}/inventory.html")
    yield page
    context.close()


@pytest.fixture
def login_page(page, settings) -> LoginPage:
    page.set_default_timeout(settings.default_timeout_ms)
    return LoginPage(page, settings.base_url).open()


@pytest.fixture
def inventory(logged_in_page, settings) -> InventoryPage:
    return InventoryPage(logged_in_page, settings.base_url)


@pytest.fixture
def cart(logged_in_page, settings) -> CartPage:
    return CartPage(logged_in_page, settings.base_url)


@pytest.fixture
def checkout(logged_in_page, settings) -> CheckoutPage:
    return CheckoutPage(logged_in_page, settings.base_url)


@pytest.fixture(scope="session")
def api_request(playwright: Playwright, settings):
    ctx = playwright.request.new_context(
        base_url=settings.api_base_url,
        extra_http_headers={"Accept": "application/json"},
    )
    yield ctx
    ctx.dispose()


@pytest.fixture(scope="session")
def booking_client(api_request, settings) -> BookingClient:
    client = BookingClient(api_request)
    client.auth(settings.api_user, settings.api_password)
    return client


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when != "call" or not report.failed:
        return
    for name in ("logged_in_page", "page"):
        page = item.funcargs.get(name)
        if page is not None:
            try:
                allure.attach(
                    page.screenshot(full_page=True),
                    name="screenshot-on-failure",
                    attachment_type=allure.attachment_type.PNG,
                )
            except Exception:  # page may already be closed
                pass
            break
