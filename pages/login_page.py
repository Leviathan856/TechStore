"""Login Page Object representing the Swag Labs login interface."""

import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


@allure.feature("Сторінка авторизації (Login Page)")
class LoginPage(BasePage):
    """Сторінковий об'єкт сторінки авторизації."""

    URL = "https://www.saucedemo.com/"

    # Локатори елементів сторінки
    USERNAME_INPUT = (By.ID, "user-name")
    PASSWORD_INPUT = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")
    ERROR_CONTAINER = (By.CSS_SELECTOR, "[data-test='error']")

    @allure.step("Користувач відкриває сторінку авторизації Swag Labs")
    def open_page(self) -> None:
        """Відкриває сторінку авторизації Swag Labs."""
        self.open_url(self.URL)

    @allure.step("Користувач вводить логін: '{username}'")
    def enter_username(self, username: str) -> None:
        """Вводить ім'я користувача."""
        self.type_text(self.USERNAME_INPUT, username)

    @allure.step("Користувач вводить пароль")
    def enter_password(self, password: str) -> None:
        """Вводить пароль користувача."""
        self.type_text(self.PASSWORD_INPUT, password)

    @allure.step("Користувач натискає кнопку 'Login'")
    def click_login(self) -> None:
        """Натискає кнопку 'Login'."""
        self.click(self.LOGIN_BUTTON)

    @allure.step("Користувач авторизується з логіном '{username}'")
    def login(self, username: str, password: str) -> None:
        """Виконує повний сценарій авторизації."""
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    @allure.step("Отримання повідомлення про помилку авторизації")
    def get_error_message(self) -> str:
        """Повертає текст помилки авторизації."""
        return self.get_text(self.ERROR_CONTAINER)
