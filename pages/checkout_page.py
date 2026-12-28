from playwright.sync_api import Page

from pages.typing import fill_until_it_stays


class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name = page.get_by_placeholder("First Name")
        self.last_name = page.get_by_placeholder("Last Name")
        self.postal_code = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name="Continue")
        self.cancel = page.get_by_role("button", name="Cancel")
        self.finish = page.get_by_role("button", name="Finish")
        self.error = page.get_by_test_id("error")
        self.item_total = page.get_by_test_id("subtotal-label")
        self.tax = page.get_by_test_id("tax-label")
        self.total = page.get_by_test_id("total-label")
        self.confirmation = page.get_by_test_id("complete-header")

    def open(self) -> None:
        self.page.goto("/checkout-step-one.html")

    def fill(self, first_name: str = "Sana", last_name: str = "Tariq", postal_code: str = "44000") -> None:
        fill_until_it_stays(self.first_name, first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
