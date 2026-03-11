import pytest
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

@pytest.mark.parametrize("product", ["onesie", "backpack"])
def test_add_individual_products_and_check_cart(driver, product):

    inventory_page = LoginPage(driver).open().login("standard_user", "secret_sauce")

    inventory_page.add_to_cart(product)

    assert inventory_page.get_cart_count() == "1"


    inventory_page.check_cart()

    assert driver.current_url == "https://www.saucedemo.com/cart.html"