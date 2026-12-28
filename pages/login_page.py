from playwright.sync_api import Page

from pages.typing import fill_until_it_stays


class LoginPage:
    def __init__(self, page: Page):
        self.page = page
        self.username = page.get_by_placeholder("Username")
        self.password = page.get_by_placeholder("Password")
        self.submit = page.get_by_role("button", name="Login")
        self.error = page.get_by_test_id("error")

    def open(self) -> None:
        self.page.goto("/")

    def sign_in(self, username: str, password: str) -> None:
        fill_until_it_stays(self.username, username)
        self.password.fill(password)
        self.submit.click()
