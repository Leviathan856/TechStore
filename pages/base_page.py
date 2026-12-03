"""Base Page Object class with explicit wait wrappers."""

import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    """Базовий клас для всіх сторінкових об'єктів з явними очікуваннями."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(self.driver, self.timeout)

    @allure.step("Відкриття веб-сторінки: {url}")
    def open_url(self, url: str) -> None:
        """Відкриває зазначену URL-адресу в браузері."""
        self.driver.get(url)

    @allure.step("Пошук видимого елемента з локатором: {locator}")
    def find(self, locator: tuple[str, str]) -> WebElement:
        """Знаходить видимий елемент на сторінці з явним очікуванням."""
        return self.wait.until(
            EC.visibility_of_element_located(locator),
            message=(
                f"Елемент з локатором {locator} "
                f"не став видимим протягом {self.timeout} с."
            ),
        )

    @allure.step("Клік по елементу з локатором: {locator}")
    def click(self, locator: tuple[str, str]) -> None:
        """Очікує клікабельності елемента та надійно виконує клік."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator),
            message=(
                f"Елемент з локатором {locator} "
                f"не став клікабельним протягом {self.timeout} с."
            ),
        )
        self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Введення тексту в поле з локатором {locator}")
    def type_text(self, locator: tuple[str, str], text: str) -> None:
        """Очищує поле введення та вводить переданий текст."""
        element = self.find(locator)
        element.clear()
        element.send_keys(text)
        if element.get_attribute("value") != text:
            self.driver.execute_script(
                """
                var input = arguments[0];
                var val = arguments[1];
                input.focus();
                var setter = Object.getOwnPropertyDescriptor(
                    window.HTMLInputElement.prototype, 'value'
                ).set;
                setter.call(input, val);
                input.dispatchEvent(new Event('input', { bubbles: true }));
                input.dispatchEvent(new Event('change', { bubbles: true }));
                """,
                element,
                text,
            )

    @allure.step("Отримання текстового вмісту елемента {locator}")
    def get_text(self, locator: tuple[str, str]) -> str:
        """Повертає видимий текстовий вміст елемента."""
        element = self.find(locator)
        return element.text

    @allure.step("Перевірка видимості елемента {locator}")
    def is_visible(self, locator: tuple[str, str]) -> bool:
        """Перевіряє, чи видимий елемент на сторінці."""
        try:
            return bool(self.find(locator))
        except Exception:
            return False

    @allure.step("Очікування фрагмента адреси URL: {partial_url}")
    def wait_for_url(self, partial_url: str) -> bool:
        """Очікує, поки адреса сторінки міститиме заданий фрагмент URL."""
        return self.wait.until(EC.url_contains(partial_url))
