import re

from playwright.sync_api import Page, expect

from fixtures.test_data import ROUTES
from pages.base_page import BasePage


class InventoryPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.title = page.locator(".title")
        self.inventory_items = page.locator(".inventory_item")
        self.sort_dropdown = page.locator('[data-test="product-sort-container"]')
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.cart_link = page.locator(".shopping_cart_link")

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/inventory\.html"))
        expect(self.title).to_have_text("Products")

    def add_product_to_cart(self, product_name: str) -> None:
        item = self.inventory_items.filter(has_text=product_name)
        item.locator("button").click()

    def remove_product_from_cart(self, product_name: str) -> None:
        item = self.inventory_items.filter(has_text=product_name)
        item.locator("button").click()

    def sort_by(self, value: str) -> None:
        self.sort_dropdown.select_option(value)

    def get_product_names(self) -> list[str]:
        return self.page.locator(".inventory_item_name").all_text_contents()

    def get_product_prices(self) -> list[float]:
        prices = self.page.locator(".inventory_item_price").all_text_contents()
        return [float(p.replace("$", "")) for p in prices]

    def expect_cart_badge_count(self, count: int) -> None:
        if count == 0:
            expect(self.cart_badge).to_have_count(0)
        else:
            expect(self.cart_badge).to_have_text(str(count))

    def open_cart(self) -> None:
        self.cart_link.click()
