from playwright.sync_api import expect

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    path = "/checkout-step-one.html"

    def fill_customer(self, first_name: str, last_name: str, postal_code: str):
        self.page.locator("[data-test='firstName']").fill(first_name)
        self.page.locator("[data-test='lastName']").fill(last_name)
        self.page.locator("[data-test='postalCode']").fill(postal_code)
        self.page.get_by_role("button", name="Continue").click()

    def item_total(self) -> float:
        text = self.page.locator("[data-test='subtotal-label']").inner_text()
        return float(text.split("$")[1])

    def finish(self):
        self.page.get_by_role("button", name="Finish").click()

    def expect_complete(self):
        expect(self.page.locator("[data-test='complete-header']")).to_have_text(
            "Thank you for your order!"
        )
