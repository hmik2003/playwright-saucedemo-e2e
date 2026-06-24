from fixtures.test_data import CHECKOUT, PRODUCTS


def _prepare_checkout(authenticated_inventory, cart_page, checkout_page):
    authenticated_inventory.add_product_to_cart(PRODUCTS["backpack"])
    authenticated_inventory.open_cart()
    cart_page.proceed_to_checkout()
    checkout_page.expect_on_step_one()


class TestCheckout:
    def test_complete_checkout(self, authenticated_inventory, cart_page, checkout_page):
        _prepare_checkout(authenticated_inventory, cart_page, checkout_page)
        checkout_page.fill_customer_info(
            CHECKOUT["first_name"], CHECKOUT["last_name"], CHECKOUT["postal_code"]
        )
        checkout_page.continue_to_overview()
        checkout_page.expect_on_step_two()
        checkout_page.expect_summary_item_count(1)
        checkout_page.finish_order()
        checkout_page.expect_order_complete()

    def test_validation_error(self, authenticated_inventory, cart_page, checkout_page):
        _prepare_checkout(authenticated_inventory, cart_page, checkout_page)
        checkout_page.continue_to_overview()
        checkout_page.expect_validation_error()

    def test_cancel_returns_to_cart(self, authenticated_inventory, cart_page, checkout_page):
        _prepare_checkout(authenticated_inventory, cart_page, checkout_page)
        checkout_page.cancel_checkout()
        cart_page.expect_loaded()

    def test_subtotal_on_overview(self, authenticated_inventory, cart_page, checkout_page):
        _prepare_checkout(authenticated_inventory, cart_page, checkout_page)
        checkout_page.fill_customer_info(
            CHECKOUT["first_name"], CHECKOUT["last_name"], CHECKOUT["postal_code"]
        )
        checkout_page.continue_to_overview()
        assert checkout_page.get_subtotal() > 0
