from fixtures.test_data import PRODUCTS


class TestCart:
    def test_add_single_product(self, authenticated_inventory, cart_page):
        authenticated_inventory.add_product_to_cart(PRODUCTS["backpack"])
        authenticated_inventory.expect_cart_badge_count(1)
        authenticated_inventory.open_cart()
        cart_page.expect_loaded()
        cart_page.expect_product_in_cart(PRODUCTS["backpack"])

    def test_add_multiple_products(self, authenticated_inventory, cart_page):
        authenticated_inventory.add_product_to_cart(PRODUCTS["backpack"])
        authenticated_inventory.add_product_to_cart(PRODUCTS["bike_light"])
        authenticated_inventory.add_product_to_cart(PRODUCTS["bolt_tshirt"])
        authenticated_inventory.expect_cart_badge_count(3)
        authenticated_inventory.open_cart()
        cart_page.expect_item_count(3)

    def test_remove_product(self, authenticated_inventory, cart_page):
        authenticated_inventory.add_product_to_cart(PRODUCTS["backpack"])
        authenticated_inventory.add_product_to_cart(PRODUCTS["bike_light"])
        authenticated_inventory.open_cart()
        cart_page.remove_product(PRODUCTS["backpack"])
        cart_page.expect_item_count(1)
        cart_page.expect_product_in_cart(PRODUCTS["bike_light"])

    def test_continue_shopping(self, authenticated_inventory, cart_page, inventory_page):
        authenticated_inventory.add_product_to_cart(PRODUCTS["fleece_jacket"])
        authenticated_inventory.open_cart()
        cart_page.continue_shopping()
        inventory_page.expect_loaded()
