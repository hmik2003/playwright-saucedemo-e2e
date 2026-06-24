import re

from playwright.sync_api import Page, expect

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_button = page.locator('[data-test="continue"]')
        self.finish_button = page.locator('[data-test="finish"]')
        self.cancel_button = page.locator('[data-test="cancel"]')
        self.error_message = page.locator('[data-test="error"]')
        self.summary_items = page.locator(".cart_item")
        self.subtotal_label = page.locator(".summary_subtotal_label")
        self.complete_header = page.locator(".complete-header")

    def fill_customer_info(self, first_name: str, last_name: str, postal_code: str) -> None:
        self.first_name_input.fill(first_name)
        self.last_name_input.fill(last_name)
        self.postal_code_input.fill(postal_code)

    def continue_to_overview(self) -> None:
        self.continue_button.click()

    def finish_order(self) -> None:
        self.finish_button.click()

    def cancel_checkout(self) -> None:
        self.cancel_button.click()

    def expect_on_step_one(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/checkout-step-one\.html"))

    def expect_on_step_two(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/checkout-step-two\.html"))

    def expect_validation_error(self) -> None:
        expect(self.error_message).to_be_visible()

    def expect_order_complete(self) -> None:
        expect(self.page).to_have_url(re.compile(r"/checkout-complete\.html"))
        expect(self.complete_header).to_have_text("Thank you for your order!")

    def expect_summary_item_count(self, count: int) -> None:
        expect(self.summary_items).to_have_count(count)

    def get_subtotal(self) -> float:
        text = self.subtotal_label.text_content() or ""
        match = re.search(r"[\d.]+", text)
        return float(match.group(0)) if match else 0.0
