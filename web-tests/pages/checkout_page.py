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
        self.wait.until(EC.text_to_be_present_in_element(self._TITLE, "Your Cart"))
        return self.driver.find_element(*self._TITLE).text

    def get_item_count(self) -> int:
        items = self.wait.until(EC.presence_of_all_elements_located(self._CART_ITEMS))
        return len(items)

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
        first_name_field = self.wait.until(EC.visibility_of_element_located(self._FIRST_NAME))
        last_name_field = self.wait.until(EC.visibility_of_element_located(self._LAST_NAME))
        postal_code_field = self.wait.until(EC.visibility_of_element_located(self._POSTAL_CODE))
        first_name_field.send_keys(first_name)
        last_name_field.send_keys(last_name)
        postal_code_field.send_keys(postal_code)
        self.wait.until(EC.element_to_be_clickable(self._CONTINUE_BTN)).click()


class CheckoutStepTwoPage:
    _TITLE = (By.CLASS_NAME, "title")
    _FINISH_BTN = (By.ID, "finish")
    _SUMMARY_TOTAL = (By.CLASS_NAME, "summary_total_label")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self) -> str:
        self.wait.until(EC.text_to_be_present_in_element(self._TITLE, "Checkout: Overview"))
        return self.driver.find_element(*self._TITLE).text

    def get_total(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._SUMMARY_TOTAL)).text

    def finish(self):
        self.wait.until(EC.element_to_be_clickable(self._FINISH_BTN)).click()


class CheckoutCompletePage:
    _HEADER = (By.CLASS_NAME, "complete-header")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_confirmation_header(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._HEADER)).text
