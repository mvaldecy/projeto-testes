import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CartPage, CheckoutStepOnePage, CheckoutStepTwoPage, CheckoutCompletePage

VALID_USER = "standard_user"
PASSWORD = "secret_sauce"


@pytest.fixture(scope="module")
def driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1920,1080")

    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service, options=options)
    yield driver
    driver.quit()


def test_login(driver):
    login = LoginPage(driver)
    login.open()
    login.login(VALID_USER, PASSWORD)

    inventory = InventoryPage(driver)
    assert inventory.get_title() == "Products"


def test_add_products_to_cart(driver):
    inventory = InventoryPage(driver)
    inventory.add_first_items_to_cart(count=2)
    assert inventory.get_cart_count() == 2


def test_cart_has_correct_items(driver):
    inventory = InventoryPage(driver)
    inventory.go_to_cart()

    cart = CartPage(driver)
    assert cart.get_title() == "Your Cart"
    assert cart.get_item_count() == 2


def test_checkout_flow(driver):
    cart = CartPage(driver)
    cart.proceed_to_checkout()

    step_one = CheckoutStepOnePage(driver)
    step_one.fill_info("João", "Silva", "01310-100")

    step_two = CheckoutStepTwoPage(driver)
    assert step_two.get_title() == "Checkout: Overview"
    assert "Total" in step_two.get_total()
    step_two.finish()

    complete = CheckoutCompletePage(driver)
    assert complete.get_confirmation_header() == "Thank you for your order!"


def test_login_with_invalid_credentials(driver):
    login = LoginPage(driver)
    login.open()
    login.login("invalid_user", "wrong_password")
    error = login.get_error_message()
    assert "Username and password do not match" in error
