from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.inventory_page import InventoryPage

class LoginPage:
    URL="https://www.saucedemo.com/"

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        return self

    def enter_username(self, username):
        field = self.wait.until(
            EC.element_to_be_clickable(self.USERNAME))
        field.clear()
        field.send_keys(username)
        return self

    def enter_password(self, password):
        field = self.wait.until(
            EC.element_to_be_clickable(self.PASSWORD))
        field.clear()
        field.send_keys(password)
        return self

    def click_login(self):
         self.wait.until(
             EC.element_to_be_clickable(self.LOGIN_BUTTON)).click()
         return InventoryPage(self.driver)

    def get_error_message(self):
        return self.wait.until(
            EC.visibility_of_element_located(self.ERROR_MESSAGE)).text


    def login(self, username, password):
        return self.enter_username(username).enter_password(password).click_login()


