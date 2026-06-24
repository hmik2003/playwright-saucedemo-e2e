from fixtures.test_data import USERS


class TestLogin:
    def test_login_success(self, login_page, inventory_page):
        login_page.goto()
        login_page.login(USERS["standard"]["username"], USERS["standard"]["password"])
        inventory_page.expect_loaded()

    def test_locked_out_user(self, login_page):
        login_page.goto()
        login_page.login(USERS["locked_out"]["username"], USERS["locked_out"]["password"])
        login_page.expect_error_message("Sorry, this user has been locked out")

    def test_invalid_credentials(self, login_page):
        login_page.goto()
        login_page.login("invalid_user", "wrong_password")
        login_page.expect_error_message("Username and password do not match")

    def test_empty_password(self, login_page):
        login_page.goto()
        login_page.login(USERS["standard"]["username"], "")
        login_page.expect_error_message("Password is required")

    def test_empty_username(self, login_page):
        login_page.goto()
        login_page.login("", USERS["standard"]["password"])
        login_page.expect_error_message("Username is required")
