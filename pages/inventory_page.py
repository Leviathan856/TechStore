"""Inventory Page Object representing the product catalog."""

import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


@allure.feature("Каталог товарів (Inventory Page)")
class InventoryPage(BasePage):
    """Сторінковий об'єкт головної сторінки каталогу товарів."""

    # Локатори елементів сторінки
    PAGE_TITLE = (By.CSS_SELECTOR, "[data-test='title']")
    BACKPACK_ADD_BUTTON = (By.ID, "add-to-cart-sauce-labs-backpack")
    BACKPACK_REMOVE_BUTTON = (By.ID, "remove-sauce-labs-backpack")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")

    @allure.step("Отримання заголовка каталогу товарів")
    def get_title_text(self) -> str:
        """Повертає заголовок сторінки каталогу."""
        return self.get_text(self.PAGE_TITLE)

    @allure.step("Користувач додає товар 'Sauce Labs Backpack' у кошик")
    def add_backpack_to_cart(self) -> None:
        """Додає товар 'Sauce Labs Backpack' у кошик."""
        self.click(self.BACKPACK_ADD_BUTTON)

    @allure.step("Отримання кількості товарів на індикаторі кошика")
    def get_cart_badge_count(self) -> str:
        """Повертає кількість товарів на індикаторі кошика."""
        return self.get_text(self.CART_BADGE)

    @allure.step("Користувач здійснює перехід до кошика")
    def open_cart(self) -> None:
        """Здійснює перехід до кошика покупця."""
        self.click(self.CART_LINK)
