import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.checkout_page import CartPage, CheckoutStepOnePage, CheckoutStepTwoPage, CheckoutCompletePage

VALID_USER = "standard_user"
PASSWORD = "secret_sauce"


def test_full_purchase_flow(driver):
    """E2E: login → add products → cart → checkout → confirmation."""
    login = LoginPage(driver)
    login.open()
    login.login(VALID_USER, PASSWORD)

    inventory = InventoryPage(driver)
    assert inventory.get_title() == "Products"

    inventory.add_first_items_to_cart(count=2)
    assert inventory.get_cart_count() == 2

    inventory.go_to_cart()
    cart = CartPage(driver)
    assert cart.get_title() == "Your Cart"
    assert cart.get_item_count() == 2
    cart.proceed_to_checkout()

    step_one = CheckoutStepOnePage(driver)
    step_one.fill_info("João", "Silva", "01310-100")

    step_two = CheckoutStepTwoPage(driver)
    assert step_two.get_title() == "Checkout: Overview"
    assert "Total" in step_two.get_total()
    step_two.finish()

    complete = CheckoutCompletePage(driver)
    assert complete.get_confirmation_header() == "Thank you for your order!"


def test_login_with_invalid_credentials(fresh_driver):
    """Validates error message on failed login attempt."""
    login = LoginPage(fresh_driver)
    login.open()
    login.login("invalid_user", "wrong_password")
    error = login.get_error_message()
    assert "Username and password do not match" in error
