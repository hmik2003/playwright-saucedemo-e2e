import json

import pytest
from shop import PRICES

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.login_page import LoginPage
from pages.products_page import ProductsPage

SITE = "https://www.saucedemo.com"


@pytest.fixture(scope="session")
def base_url():
    return SITE


@pytest.fixture(scope="session", autouse=True)
def _test_ids(playwright):
    playwright.selectors.set_test_id_attribute("data-test")


@pytest.fixture
def page(page):
    page.set_default_timeout(10_000)
    return page


@pytest.fixture
def sign_in(context):
    """Signs a user in with the same cookie the login form sets. Only the login tests use the form."""

    def as_user(username: str) -> None:
        context.add_cookies([{"name": "session-username", "value": username, "url": SITE}])

    return as_user


@pytest.fixture
def signed_in(sign_in):
    sign_in("standard_user")


@pytest.fixture
def has_in_cart(context):
    """Fills the cart before the page opens. The shop keeps the cart in the browser."""

    def fill(*names: str) -> None:
        # The shop numbers its products in this order
        ids = {"Sauce Labs Bike Light": 0, "Sauce Labs Bolt T-Shirt": 1, "Sauce Labs Onesie": 2}
        ids |= {"Test.allTheThings() T-Shirt (Red)": 3, "Sauce Labs Backpack": 4, "Sauce Labs Fleece Jacket": 5}
        assert ids.keys() == PRICES.keys()
        cart = json.dumps([ids[name] for name in names])
        context.add_init_script(
            f"if (!sessionStorage.filled) {{ sessionStorage.filled = 1; localStorage['cart-contents'] = '{cart}' }}"
        )

    return fill


@pytest.fixture
def login(page):
    return LoginPage(page)


@pytest.fixture
def products(page):
    return ProductsPage(page)


@pytest.fixture
def cart(page):
    return CartPage(page)


@pytest.fixture
def checkout(page):
    return CheckoutPage(page)
