import pytest
from playwright.sync_api import expect
from shop import PRICES

pytestmark = pytest.mark.usefixtures("signed_in")


def test_every_product_has_the_right_price(products):
    products.open()
    expect(products.items).to_have_count(len(PRICES))
    for name, price in PRICES.items():
        expect(products.item(name).get_by_test_id("inventory-item-price")).to_have_text(f"${price}")


@pytest.mark.parametrize(
    ("option", "order"),
    [
        ("Name (A to Z)", sorted(PRICES)),
        ("Name (Z to A)", sorted(PRICES, reverse=True)),
        # Two products cost the same. The shop then keeps them in alphabetical order.
        ("Price (low to high)", sorted(sorted(PRICES), key=PRICES.get)),
        ("Price (high to low)", sorted(sorted(PRICES), key=lambda name: -PRICES[name])),
    ],
)
def test_sorting(products, option, order):
    products.open()
    products.sort.select_option(option)
    expect(products.names).to_have_text(order)


def test_the_detail_page_shows_the_same_product(page, products):
    products.open()
    description = products.item("Sauce Labs Onesie").get_by_test_id("inventory-item-desc").inner_text()
    products.names.get_by_text("Sauce Labs Onesie").click()
    # A list waits until the page shows exactly one product
    expect(products.names).to_have_text(["Sauce Labs Onesie"])
    expect(products.prices).to_have_text("$7.99")
    expect(page.get_by_test_id("inventory-item-desc")).to_have_text(description)


def test_a_product_added_on_its_detail_page_is_in_the_cart(page, products, cart):
    products.open()
    products.names.get_by_text("Sauce Labs Backpack").click()
    expect(products.names).to_have_text(["Sauce Labs Backpack"])
    page.get_by_role("button", name="Add to cart").click()
    products.cart_link.click()
    expect(cart.names).to_have_text(["Sauce Labs Backpack"])
