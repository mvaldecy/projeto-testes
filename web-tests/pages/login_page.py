from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPage:
    URL = "https://www.saucedemo.com/"

    _USERNAME = (By.ID, "user-name")
    _PASSWORD = (By.ID, "password")
    _LOGIN_BTN = (By.ID, "login-button")
    _ERROR_MSG = (By.CSS_SELECTOR, "[data-test='error']")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def open(self):
        self.driver.get(self.URL)
        self.wait.until(EC.visibility_of_element_located(self._USERNAME))

    def login(self, username: str, password: str):
        username_field = self.wait.until(EC.visibility_of_element_located(self._USERNAME))
        password_field = self.wait.until(EC.visibility_of_element_located(self._PASSWORD))
        username_field.clear()
        password_field.clear()
        username_field.send_keys(username)
        password_field.send_keys(password)
        self.wait.until(EC.element_to_be_clickable(self._LOGIN_BTN)).click()

    def get_error_message(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._ERROR_MSG)).text
