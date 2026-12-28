from playwright.sync_api import Locator


def fill_until_it_stays(field: Locator, text: str) -> None:
    """Just after the page opens it can clear the first text typed. A person is never that fast, a test is."""
    for _ in range(5):
        field.fill(text)
        if field.input_value() == text:
            return
        field.page.wait_for_timeout(100)
    raise AssertionError(f"The page keeps clearing the text {text!r}")
