"""E2E test suite for complete user purchasing flow in Swag Labs."""

import allure
import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from utils.data_generator import generate_user_data


@allure.feature("Оформлення замовлення (E2E Purchase Flow)")
@allure.story("Успішна наскрізна покупка товару Sauce Labs Backpack")
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.e2e
def test_buying_process(driver):
    """
    Наскрізний E2E тест процесу оформлення покупки:
    1. Авторизація за стандартним користувачем.
    2. Додавання товару 'Sauce Labs Backpack' у кошик.
    3. Перехід у кошик та перевірка наявності обраного товару.
    4. Перехід до оформлення (Checkout).
    5. Заповнення форми доставки згенерованими даними.
    6. Підтвердження замовлення (Finish).
    7. Перевірка фінального повідомлення 'Thank you for your order!'.
    """
    item_title = "Sauce Labs Backpack"
    user_data = generate_user_data()

    with allure.step("1. Авторизація у веб-додатку Swag Labs"):
        login_page = LoginPage(driver)
        login_page.open_page()
        login_page.login("standard_user", "secret_sauce")

    with allure.step("2. Додавання товару 'Sauce Labs Backpack' до кошика"):
        inventory_page = InventoryPage(driver)
        assert inventory_page.get_title_text() == "Products"
        inventory_page.add_backpack_to_cart()
        assert inventory_page.get_cart_badge_count() == "1"

    with allure.step("3. Перехід у кошик та верифікація обраного товару"):
        inventory_page.open_cart()
        cart_page = CartPage(driver)
        assert cart_page.get_title_text() == "Your Cart"
        assert cart_page.is_item_in_cart(item_title)
        assert cart_page.get_item_name() == item_title

    with allure.step("4. Початок оформлення покупки (Checkout)"):
        cart_page.click_checkout()

    with allure.step("5. Заповнення контактних даних доставки"):
        checkout_page = CheckoutPage(driver)
        assert checkout_page.get_title_text() == "Checkout: Your Information"
        checkout_page.fill_shipping_info(
            first_name=user_data["first_name"],
            last_name=user_data["last_name"],
            postal_code=user_data["postal_code"],
        )
        checkout_page.click_continue()

    with allure.step("6. Огляд деталей замовлення та підтвердження покупки"):
        assert checkout_page.get_title_text() == "Checkout: Overview"
        assert checkout_page.get_overview_item_name() == item_title
        checkout_page.click_finish()

    with allure.step("7. Верифікація успішного завершення замовлення"):
        assert checkout_page.get_title_text() == "Checkout: Complete!"
        complete_header = checkout_page.get_complete_header()
        assert complete_header == "Thank you for your order!"
