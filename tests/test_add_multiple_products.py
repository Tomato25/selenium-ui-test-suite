import pytest
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


def test_add_multiple_products_and_check_cart(driver):

    inventory_page = LoginPage(driver).open().login("standard_user", "secret_sauce")

    products = ["onesie", "backpack"]

    for i, product in enumerate(products, start=1):
        inventory_page.add_to_cart(product, expected_count=i)

    assert inventory_page.get_cart_count() == "2"

    inventory_page.check_cart()

    assert driver.current_url == "https://www.saucedemo.com/cart.html"