import pytest
from playwright.sync_api import expect
from shop import PASSWORD


def test_a_customer_signs_in_and_sees_the_products(login, products):
    login.open()
    login.sign_in("standard_user", PASSWORD)
    expect(products.title).to_have_text("Products")
    expect(products.items).to_have_count(6)


@pytest.mark.parametrize(
    ("username", "password", "message"),
    [
        ("standard_user", "wrong", "Username and password do not match any user in this service"),
        ("nobody", PASSWORD, "Username and password do not match any user in this service"),
        ("STANDARD_USER", PASSWORD, "Username and password do not match any user in this service"),
        ("", PASSWORD, "Username is required"),
        ("standard_user", "", "Password is required"),
        ("locked_out_user", PASSWORD, "Sorry, this user has been locked out."),
    ],
    ids=["wrong password", "unknown user", "capital letters", "no username", "no password", "locked out"],
)
def test_sign_in_is_refused(page, login, username, password, message):
    login.open()
    login.sign_in(username, password)
    expect(login.error).to_have_text(f"Epic sadface: {message}")
    expect(page).to_have_url("/")


@pytest.mark.parametrize("path", ["inventory", "cart", "checkout-step-one", "checkout-step-two", "checkout-complete"])
def test_pages_need_a_signed_in_user(page, login, path):
    page.goto(f"/{path}.html")
    expect(login.error).to_have_text(f"Epic sadface: You can only access '/{path}.html' when you are logged in.")


def test_after_signing_out_the_shop_is_closed(page, login, products):
    login.open()
    login.sign_in("standard_user", PASSWORD)
    page.get_by_role("button", name="Open Menu").click()
    page.get_by_role("button", name="Logout").click()
    expect(login.submit).to_be_visible()
    products.open()
    expect(login.error).to_contain_text("when you are logged in")
