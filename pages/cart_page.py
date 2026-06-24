import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CartPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.cart_items = page.locator(".cart_item")
        self.checkout_button = page.locator('[data-test="checkout"]')
        self.continue_shopping_button = page.locator('[data-test="continue-shopping"]')

    def expect_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/cart\.html"))

    def expect_item_count(self, count: int) -> None:
        expect(self.cart_items).to_have_count(count)

    def expect_product_in_cart(self, product_name: str) -> None:
        expect(self.cart_items.filter(has_text=product_name)).to_be_visible()

    def remove_product(self, product_name: str) -> None:
        item = self.cart_items.filter(has_text=product_name)
        item.locator("button").click()

    def proceed_to_checkout(self) -> None:
        self.checkout_button.click()

    def continue_shopping(self) -> None:
        self.continue_shopping_button.click()
