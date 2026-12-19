from pages.base_page import BasePage


class CartPage(BasePage):
    path = "/cart.html"

    def item_names(self) -> list[str]:
        return self.page.locator("[data-test='inventory-item-name']").all_inner_texts()

    def checkout(self):
        self.page.get_by_role("button", name="Checkout").click()
