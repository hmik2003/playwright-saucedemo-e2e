"""
SauceDemo has users who see a broken version of the shop. The same seven checks run for each of them.

KNOWN_BUGS lists what is broken for whom. Those checks are expected to fail, and strict=True turns the
run red when one of them starts to pass. A new bug is not in the list, so it turns the run red as well.
"""

import pytest
from playwright.sync_api import expect
from shop import PRICES

USERS = ["standard_user", "performance_glitch_user", "problem_user", "error_user", "visual_user"]
KNOWN_BUGS = {
    "problem_user": {"pictures", "opens", "sorts", "adds", "last_name"},
    "error_user": {"sorts", "adds", "last_name", "finishes"},
    "visual_user": {"pictures", "prices"},
}


def for_every_user(check: str):
    return pytest.mark.parametrize(
        "user",
        [
            pytest.param(user, marks=pytest.mark.xfail(strict=True, reason=f"Known bug for {user}: {check}"))
            if check in KNOWN_BUGS.get(user, ())
            else user
            for user in USERS
        ],
    )


@pytest.fixture(autouse=True)
def _waiting_time(page, sign_in, user):
    sign_in(user)
    # performance_glitch_user is slow on purpose and gets more time. For users with known bugs,
    # a longer wait would only make the run slower: a click on a broken button never works.
    seconds = 5 if user in KNOWN_BUGS else 20
    page.set_default_timeout(seconds * 1000)
    expect.set_options(timeout=seconds * 1000)
    yield
    expect.set_options(timeout=5_000)


@for_every_user("pictures")
def test_every_product_has_its_own_picture(products, user):
    products.open()
    expect(products.items).to_have_count(6)
    pictures = products.items.locator("img").evaluate_all("images => images.map(image => image.src)")
    assert len(set(pictures)) == 6, "Some products share a picture"
    assert not [name for name in pictures if "404" in name], "A product shows the picture for a missing page"


@for_every_user("prices")
def test_the_prices_are_right(products, user):
    products.open()
    expect(products.prices).to_have_text([f"${PRICES[name]}" for name in sorted(PRICES)])


@for_every_user("opens")
def test_a_click_opens_the_right_product(products, user):
    products.open()
    products.names.get_by_text("Sauce Labs Backpack").click()
    expect(products.names).to_have_text(["Sauce Labs Backpack"])


@for_every_user("sorts")
def test_the_list_can_be_sorted(page, products, user):
    page.on("dialog", lambda dialog: dialog.accept())
    products.open()
    products.sort.select_option("Name (Z to A)")
    expect(products.names).to_have_text(sorted(PRICES, reverse=True))


@for_every_user("adds")
def test_every_product_can_be_added(products, user):
    products.open()
    products.add(*PRICES)
    expect(products.cart_badge).to_have_text("6")


@for_every_user("last_name")
def test_the_last_name_can_be_typed(checkout, has_in_cart, user):
    has_in_cart("Sauce Labs Backpack")
    checkout.open()
    checkout.fill(last_name="Tariq")
    expect(checkout.last_name).to_have_value("Tariq")


@for_every_user("finishes")
def test_an_order_can_be_finished(page, checkout, has_in_cart, user):
    has_in_cart("Sauce Labs Backpack")
    page.goto("/checkout-step-two.html")
    checkout.finish.click()
    expect(checkout.confirmation).to_be_visible()
