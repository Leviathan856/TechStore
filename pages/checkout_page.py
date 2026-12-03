"""Checkout Page Object representing the full checkout workflow."""

import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


@allure.feature("Оформлення замовлення (Checkout Page)")
class CheckoutPage(BasePage):
    """Сторінковий об'єкт оформлення замовлення (інформація, огляд, фініш)."""

    # Локатори кроку 1: Введення даних доставки
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    CANCEL_BUTTON = (By.ID, "cancel")

    # Локатори кроку 2: Огляд замовлення
    OVERVIEW_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    FINISH_BUTTON = (By.ID, "finish")

    # Локатори кроку 3: Підтвердження замовлення
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    COMPLETE_TEXT = (By.CLASS_NAME, "complete-text")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    @allure.step("Отримання заголовка кроку оформлення замовлення")
    def get_title_text(self) -> str:
        """Повертає заголовок поточної секції чекауту."""
        return self.get_text(self.PAGE_TITLE)

    @allure.step("Введення імені клієнта: '{first_name}'")
    def enter_first_name(self, first_name: str) -> None:
        """Вводить ім'я покупця."""
        self.type_text(self.FIRST_NAME_INPUT, first_name)

    @allure.step("Введення прізвища клієнта: '{last_name}'")
    def enter_last_name(self, last_name: str) -> None:
        """Вводить прізвище покупця."""
        self.type_text(self.LAST_NAME_INPUT, last_name)

    @allure.step("Введення поштового індексу: '{postal_code}'")
    def enter_postal_code(self, postal_code: str) -> None:
        """Вводить поштовий індекс покупця."""
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)

    @allure.step(
        "Заповнення форми доставки: {first_name} {last_name}, {postal_code}"
    )
    def fill_shipping_info(
        self, first_name: str, last_name: str, postal_code: str
    ) -> None:
        """Заповнює всю форму доставки клієнта."""
        self.enter_first_name(first_name)
        self.enter_last_name(last_name)
        self.enter_postal_code(postal_code)

    @allure.step("Користувач натискає кнопку 'Continue'")
    def click_continue(self) -> None:
        """Натискає кнопку 'Continue' для переходу до кроку огляду."""
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Отримання назви товару на кроці огляду замовлення")
    def get_overview_item_name(self) -> str:
        """Повертає назву товару на кроці огляду замовлення."""
        return self.get_text(self.OVERVIEW_ITEM_NAME)

    @allure.step("Користувач натискає кнопку 'Finish' для підтвердження")
    def click_finish(self) -> None:
        """Натискає кнопку 'Finish' для підтвердження замовлення."""
        self.click(self.FINISH_BUTTON)

    @allure.step("Отримання фінального повідомлення про успішне оформлення")
    def get_complete_header(self) -> str:
        """Повертає головний текст фінального підтвердження замовлення."""
        return self.get_text(self.COMPLETE_HEADER)

    @allure.step("Отримання додаткового опису виконання замовлення")
    def get_complete_text(self) -> str:
        """Повертає додатковий опис успішного завершення замовлення."""
        return self.get_text(self.COMPLETE_TEXT)
