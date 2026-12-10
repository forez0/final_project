import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class InventoryPage(BasePage):
    PAGE_TITLE = (By.CLASS_NAME, "title")
    INVENTORY_ITEM = (By.CLASS_NAME, "inventory_item")
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    ITEM_PRICES = (By.CLASS_NAME, "inventory_item_price")
    CART_LINK = (By.CLASS_NAME, "shopping_cart_link")
    CART_BADGE = (By.CLASS_NAME, "shopping_cart_badge")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")
    BURGER_MENU = (By.ID, "react-burger-menu-btn")
    LOGOUT_LINK = (By.ID, "logout_sidebar_link")

    # Сортування: значення атрибута value у випадаючому списку
    SORT_NAME_ASC = "az"
    SORT_NAME_DESC = "za"
    SORT_PRICE_ASC = "lohi"
    SORT_PRICE_DESC = "hilo"

    @staticmethod
    def _item_slug(item_name: str) -> str:
        """«Sauce Labs Backpack» -> «sauce-labs-backpack»."""
        return item_name.lower().replace(" ", "-")

    def _add_button(self, item_name: str) -> tuple:
        return (By.ID, f"add-to-cart-{self._item_slug(item_name)}")

    def _remove_button(self, item_name: str) -> tuple:
        return (By.ID, f"remove-{self._item_slug(item_name)}")

    @allure.step("Перевірка, що відкрито сторінку товарів")
    def is_opened(self) -> bool:
        self.wait_for_url_contains("inventory")
        return self.get_text(self.PAGE_TITLE) == "Products"

    @allure.step("Користувач додає товар «{item_name}» до кошика")
    def add_to_cart(self, item_name: str) -> "InventoryPage":
        self.click(self._add_button(item_name))
        return self

    @allure.step("Користувач видаляє товар «{item_name}» з кошика")
    def remove_from_cart(self, item_name: str) -> "InventoryPage":
        self.click(self._remove_button(item_name))
        return self

    @allure.step("Отримання кількості товарів на значку кошика")
    def get_cart_count(self) -> int:
        if not self.driver.find_elements(*self.CART_BADGE):
            return 0
        return int(self.get_text(self.CART_BADGE))

    @allure.step("Користувач переходить до кошика")
    def go_to_cart(self) -> None:
        self.click(self.CART_LINK)

    @allure.step("Користувач сортує товари за параметром «{option}»")
    def sort_by(self, option: str) -> "InventoryPage":
        self.select_by_value(self.SORT_DROPDOWN, option)
        return self

    @allure.step("Отримання назв усіх товарів")
    def get_item_names(self) -> list[str]:
        return self.get_texts(self.ITEM_NAMES)

    @allure.step("Отримання цін усіх товарів")
    def get_item_prices(self) -> list[float]:
        return [float(p.replace("$", "")) for p in self.get_texts(self.ITEM_PRICES)]

    @allure.step("Отримання кількості товарів на сторінці")
    def get_items_count(self) -> int:
        return len(self.find_all(self.INVENTORY_ITEM))

    @allure.step("Користувач виходить із системи")
    def logout(self) -> None:
        self.click(self.BURGER_MENU)
        self.click(self.LOGOUT_LINK)
