import pytest
from pages.login_page import LoginPage

def test_valid_login(driver):
    login_page = LoginPage(driver)
    login_page.open().login("standard_user", "secret_sauce")

    assert driver.current_url == "https://www.saucedemo.com/inventory.html"

@pytest.mark.parametrize("username, password", [
    ("", "secret_sauce"),
    ("standard_user", ""),
    ("", ""),
])

def test_empty_credentials(driver, username, password):
    login_page = LoginPage(driver)
    login_page.open().login(username, password)

    error = login_page.get_error_message()
    assert error != ""