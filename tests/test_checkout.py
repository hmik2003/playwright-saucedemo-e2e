from decimal import ROUND_HALF_UP, Decimal

import pytest
from playwright.sync_api import expect
from shop import PRICES, TAX_RATE

pytestmark = pytest.mark.usefixtures("signed_in")


def test_from_the_shop_to_a_finished_order(products, cart, checkout):
    products.open()
    products.add("Sauce Labs Backpack")
    products.cart_link.click()
    cart.checkout.click()
    checkout.fill()
    checkout.continue_button.click()
    checkout.finish.click()
    expect(checkout.confirmation).to_have_text("Thank you for your order!")
    expect(products.cart_badge).to_have_count(0)


@pytest.mark.parametrize(
    "names",
    [["Sauce Labs Onesie"], ["Sauce Labs Backpack", "Sauce Labs Bike Light", "Sauce Labs Bolt T-Shirt"], list(PRICES)],
    ids=["one product", "three products", "every product"],
)
def test_the_amounts_add_up(has_in_cart, checkout, names):
    has_in_cart(*names)
    checkout.open()
    checkout.fill()
    checkout.continue_button.click()

    item_total = sum(PRICES[name] for name in names)
    tax = (item_total * TAX_RATE).quantize(Decimal("0.01"), ROUND_HALF_UP)
    expect(checkout.item_total).to_have_text(f"Item total: ${item_total}")
    expect(checkout.tax).to_have_text(f"Tax: ${tax}")
    expect(checkout.total).to_have_text(f"Total: ${item_total + tax}")


@pytest.mark.parametrize(
    ("missing", "message"),
    [
        ("first_name", "First Name is required"),
        ("last_name", "Last Name is required"),
        ("postal_code", "Postal Code is required"),
    ],
)
def test_every_field_is_required(has_in_cart, checkout, missing, message):
    has_in_cart("Sauce Labs Backpack")
    checkout.open()
    checkout.fill(**{missing: ""})
    checkout.continue_button.click()
    expect(checkout.error).to_have_text(f"Error: {message}")


def test_cancel_goes_back_to_a_full_cart(page, has_in_cart, cart, checkout):
    has_in_cart("Sauce Labs Backpack")
    checkout.open()
    checkout.cancel.click()
    expect(page).to_have_url("/cart.html")
    expect(cart.names).to_have_text(["Sauce Labs Backpack"])
