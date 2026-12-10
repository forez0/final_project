import allure
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CartPage(BasePage):
    CART_ITEM = (By.CLASS_NAME, "cart_item")
    CART_ITEM_NAMES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    CHECKOUT_BUTTON = (By.ID, "checkout")
    CONTINUE_SHOPPING_BUTTON = (By.ID, "continue-shopping")

    def _wait_page_loaded(self) -> None:
        """Чекаємо, доки відкриється сторінка кошика та з'явиться кнопка Checkout."""
        self.wait_for_url_contains("cart")
        self.find(self.CHECKOUT_BUTTON)

    def _current_item_names(self) -> list[str]:
        return [el.text for el in self.driver.find_elements(*self.CART_ITEM_NAMES)]

    @allure.step("Перевірка, що відкрито сторінку кошика")
    def is_opened(self) -> bool:
        self._wait_page_loaded()
        return True

    @allure.step("Отримання назв товарів у кошику")
    def get_item_names(self) -> list[str]:
        self._wait_page_loaded()
        return self._current_item_names()

    @allure.step("Перевірка наявності товару «{item_name}» у кошику")
    def has_item(self, item_name: str) -> bool:
        self._wait_page_loaded()
        try:
            self.wait.until(lambda _: item_name in self._current_item_names())
            return True
        except TimeoutException:
            return False

    @allure.step("Користувач видаляє товар «{item_name}» з кошика")
    def remove_item(self, item_name: str) -> "CartPage":
        slug = item_name.lower().replace(" ", "-")
        locator = (By.ID, f"remove-{slug}")
        self.click(locator)
        self.is_not_present(locator)
        return self

    @allure.step("Користувач натискає кнопку «Checkout»")
    def click_checkout(self) -> None:
        self.click(self.CHECKOUT_BUTTON)

    @allure.step("Користувач натискає кнопку «Continue Shopping»")
    def continue_shopping(self) -> None:
        self.click(self.CONTINUE_SHOPPING_BUTTON)
