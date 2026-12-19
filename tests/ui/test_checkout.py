import allure
import pytest

from utils.data_loader import load_json

DATA = load_json("checkout.json")


@allure.feature("Checkout")
@pytest.mark.ui
@pytest.mark.regression
def test_end_to_end_checkout(inventory, cart, checkout):
    for product in DATA["products"]:
        inventory.add_to_cart(product)
    expected_total = sum(
        float(
            inventory.item(p)
            .locator("[data-test='inventory-item-price']")
            .inner_text()
            .replace("$", "")
        )
        for p in DATA["products"]
    )
    inventory.open_cart()
    assert sorted(cart.item_names()) == sorted(DATA["products"])

    cart.checkout()
    c = DATA["customer"]
    checkout.fill_customer(c["first_name"], c["last_name"], c["postal_code"])
    assert checkout.item_total() == pytest.approx(expected_total)
    checkout.finish()
    checkout.expect_complete()
