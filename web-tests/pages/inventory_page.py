from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class InventoryPage:
    _TITLE = (By.CLASS_NAME, "title")
    _ITEM_BTN = (By.CSS_SELECTOR, ".inventory_item button")
    _CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    _CART_LINK = (By.CLASS_NAME, "shopping_cart_link")

    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def get_title(self) -> str:
        return self.wait.until(EC.visibility_of_element_located(self._TITLE)).text

    def add_first_items_to_cart(self, count: int = 2):
        for index in range(count):
            buttons = self.wait.until(lambda driver: driver.find_elements(*self._ITEM_BTN))
            self.wait.until(EC.element_to_be_clickable(buttons[index])).click()

    def get_cart_count(self) -> int:
        badge = self.wait.until(EC.visibility_of_element_located(self._CART_BADGE))
        return int(badge.text)

    def go_to_cart(self):
        self.wait.until(EC.element_to_be_clickable(self._CART_LINK)).click()
