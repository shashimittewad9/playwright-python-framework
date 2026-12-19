from playwright.sync_api import expect

from pages.base_page import BasePage


class InventoryPage(BasePage):
    path = "/inventory.html"

    @property
    def title(self):
        return self.page.locator("[data-test='title']")

    @property
    def cart_badge(self):
        return self.page.locator("[data-test='shopping-cart-badge']")

    def expect_loaded(self):
        expect(self.title).to_have_text("Products")

    def item(self, name: str):
        return self.page.locator("[data-test='inventory-item']").filter(has_text=name)

    def add_to_cart(self, name: str):
        self.log.info("Adding %s to cart", name)
        self.item(name).get_by_role("button", name="Add to cart").click()

    def remove_from_cart(self, name: str):
        self.item(name).get_by_role("button", name="Remove").click()

    def sort_by(self, option_label: str):
        self.page.locator("[data-test='product-sort-container']").select_option(label=option_label)

    def prices(self) -> list[float]:
        texts = self.page.locator("[data-test='inventory-item-price']").all_inner_texts()
        return [float(t.replace("$", "")) for t in texts]

    def open_cart(self):
        self.page.locator("[data-test='shopping-cart-link']").click()
