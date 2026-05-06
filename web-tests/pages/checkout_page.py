from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class CartPage:
    _TITLE = (By.CLASS_NAME, "title")
    _CHECKOUT_BTN = (By.ID, "checkout")
    _CART_ITEMS = (By.CLASS_NAME, "cart_item")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._TITLE)).text

    def get_item_count(self) -> int:
        return len(self.driver.find_elements(*self._CART_ITEMS))

    def proceed_to_checkout(self):
        self.wait.until(EC.element_to_be_clickable(self._CHECKOUT_BTN)).click()


class CheckoutStepOnePage:
    _FIRST_NAME = (By.ID, "first-name")
    _LAST_NAME = (By.ID, "last-name")
    _POSTAL_CODE = (By.ID, "postal-code")
    _CONTINUE_BTN = (By.ID, "continue")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def fill_info(self, first_name: str, last_name: str, postal_code: str):
        self.wait.until(EC.visibility_of_element_located(self._FIRST_NAME)).send_keys(first_name)
        self.driver.find_element(*self._LAST_NAME).send_keys(last_name)
        self.driver.find_element(*self._POSTAL_CODE).send_keys(postal_code)
        self.driver.find_element(*self._CONTINUE_BTN).click()


class CheckoutStepTwoPage:
    _TITLE = (By.CLASS_NAME, "title")
    _FINISH_BTN = (By.ID, "finish")
    _SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._TITLE)).text

    def get_total(self) -> str:
        return self.driver.find_element(*self._SUMMARY_TOTAL).text

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self._FINISH_BTN)).click()


class CheckoutCompletePage:
    _HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_confirmation_header(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._HEADER)).text
