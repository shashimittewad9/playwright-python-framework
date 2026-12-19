import allure
import pytest

from pages.inventory_page import InventoryPage
from utils.data_loader import load_json

INVALID = load_json("users.json")["invalid"]


@allure.feature("Login")
@pytest.mark.ui
@pytest.mark.smoke
def test_standard_user_can_log_in(login_page, users, settings):
    login_page.login(users["standard"]["username"], users["standard"]["password"])
    InventoryPage(login_page.page, settings.base_url).expect_loaded()


@allure.feature("Login")
@pytest.mark.ui
@pytest.mark.regression
def test_locked_out_user_sees_error(login_page, users):
    login_page.login(users["locked"]["username"], users["locked"]["password"])
    login_page.expect_error("Sorry, this user has been locked out")


@allure.feature("Login")
@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize("case", INVALID, ids=lambda c: c["error"][:30])
def test_invalid_credentials_show_error(login_page, case):
    login_page.login(case["username"], case["password"])
    login_page.expect_error(case["error"])
