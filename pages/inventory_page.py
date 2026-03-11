from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class InventoryPage:
    URL = "https://www.saucedemo.com/inventory.html"

    ADD_TO_CART = "add-to-cart-sauce-labs-"
    CART_BUTTON = (By.CSS_SELECTOR, ".shopping_cart_link")
    CART_BADGE = (By.CSS_SELECTOR, ".shopping_cart_badge")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        return self

    def add_to_cart(self, product, expected_count=None):
        self.wait.until(
            EC.element_to_be_clickable((By.ID, self.ADD_TO_CART + product))).click()
        if expected_count:
            self.wait_for_cart_count(expected_count)
        return self

    def get_cart_count(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.CART_BADGE)).text

    def wait_for_cart_count(self, expected_count):
        self.wait.until(
            EC.text_to_be_present_in_element(self.CART_BADGE, str(expected_count))
        )
        return self

    def check_cart(self):
        self.wait.until(
            EC.element_to_be_clickable(self.CART_BUTTON)).click()
        return self




