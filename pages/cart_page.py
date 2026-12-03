"""Cart Page Object representing the shopping cart."""

import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


@allure.feature("Кошик покупця (Cart Page)")
class CartPage(BasePage):
    """Сторінковий об'єкт сторінки кошика."""

    # Локатори елементів сторінки
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    CART_ITEM_NAME = (By.CLASS_NAME, "inventory_item_name")
    CART_ITEM_PRICE = (By.CLASS_NAME, "inventory_item_price")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    @allure.step("Отримання заголовка сторінки кошика")
    def get_title_text(self) -> str:
        """Повертає заголовок сторінки кошика."""
        return self.get_text(self.PAGE_TITLE)

    @allure.step("Отримання назви товару в кошику")
    def get_item_name(self) -> str:
        """Повертає найменування товару, наявного в кошику."""
        return self.get_text(self.CART_ITEM_NAME)

    @allure.step("Перевірка наявності товару '{item_name}' у кошику")
    def is_item_in_cart(self, item_name: str) -> bool:
        """Перевіряє наявність товару з указаною назвою у кошику."""
        try:
            return self.get_item_name() == item_name
        except Exception:
            return False

    @allure.step("Користувач натискає кнопку 'Checkout'")
    def click_checkout(self) -> None:
        """Натискає кнопку переходу до оформлення замовлення (Checkout)."""
        self.click(self.CHECKOUT_BUTTON)
