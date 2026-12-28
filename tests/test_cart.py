import pytest
from playwright.sync_api import expect

pytestmark = pytest.mark.usefixtures("signed_in")


def test_the_badge_counts_up_and_down(products):
    products.open()
    expect(products.cart_badge).to_have_count(0)
    products.add("Sauce Labs Backpack", "Sauce Labs Onesie")
    expect(products.cart_badge).to_have_text("2")
    products.remove("Sauce Labs Backpack")
    expect(products.cart_badge).to_have_text("1")
    products.remove("Sauce Labs Onesie")
    expect(products.cart_badge).to_have_count(0)


def test_the_cart_lists_what_was_added(products, cart):
    products.open()
    products.add("Sauce Labs Fleece Jacket", "Sauce Labs Bike Light")
    products.cart_link.click()
    expect(cart.names).to_have_text(["Sauce Labs Fleece Jacket", "Sauce Labs Bike Light"])


def test_removing_one_product_keeps_the_other(has_in_cart, products, cart):
    has_in_cart("Sauce Labs Backpack", "Sauce Labs Onesie")
    cart.open()
    cart.remove("Sauce Labs Backpack")
    expect(cart.names).to_have_text(["Sauce Labs Onesie"])
    expect(products.cart_badge).to_have_text("1")


def test_the_cart_survives_a_reload(page, has_in_cart, cart):
    has_in_cart("Sauce Labs Backpack")
    cart.open()
    page.reload()
    expect(cart.names).to_have_text(["Sauce Labs Backpack"])


def test_continue_shopping_keeps_the_cart(has_in_cart, products, cart):
    has_in_cart("Sauce Labs Backpack")
    cart.open()
    cart.continue_shopping.click()
    expect(products.title).to_have_text("Products")
    expect(products.item("Sauce Labs Backpack").get_by_role("button", name="Remove")).to_be_visible()
