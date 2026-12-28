from playwright.sync_api import Page


class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.names = page.get_by_test_id("inventory-item-name")
        self.items = page.get_by_test_id("inventory-item")
        self.checkout = page.get_by_role("button", name="Checkout")
        self.continue_shopping = page.get_by_role("button", name="Continue Shopping")

    def open(self) -> None:
        self.page.goto("/cart.html")

    def remove(self, name: str) -> None:
        self.items.filter(has_text=name).get_by_role("button", name="Remove").click()
