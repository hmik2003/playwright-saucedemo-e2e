from playwright.sync_api import Locator, Page


class ProductsPage:
    def __init__(self, page: Page):
        self.page = page
        self.title = page.get_by_test_id("title")
        self.items = page.get_by_test_id("inventory-item")
        self.names = page.get_by_test_id("inventory-item-name")
        self.prices = page.get_by_test_id("inventory-item-price")
        self.sort = page.get_by_test_id("product-sort-container")
        self.cart_link = page.get_by_test_id("shopping-cart-link")
        self.cart_badge = page.get_by_test_id("shopping-cart-badge")

    def open(self) -> None:
        self.page.goto("/inventory.html")

    def item(self, name: str) -> Locator:
        return self.items.filter(has_text=name)

    def add(self, *names: str) -> None:
        for name in names:
            self.item(name).get_by_role("button", name="Add to cart").click()

    def remove(self, name: str) -> None:
        self.item(name).get_by_role("button", name="Remove").click()
