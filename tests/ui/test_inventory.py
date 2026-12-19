import allure
import pytest
from playwright.sync_api import expect


@allure.feature("Inventory")
@pytest.mark.ui
@pytest.mark.smoke
def test_add_and_remove_item_updates_cart_badge(inventory):
    inventory.add_to_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_have_text("1")
    inventory.remove_from_cart("Sauce Labs Backpack")
    expect(inventory.cart_badge).to_be_hidden()


@allure.feature("Inventory")
@pytest.mark.ui
@pytest.mark.regression
@pytest.mark.parametrize(
    "label, reverse",
    [("Price (low to high)", False), ("Price (high to low)", True)],
)
def test_sort_by_price(inventory, label, reverse):
    inventory.sort_by(label)
    prices = inventory.prices()
    assert prices == sorted(prices, reverse=reverse)
