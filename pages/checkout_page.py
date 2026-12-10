import allure
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CheckoutPage(BasePage):
    # Крок 1: інформація про доставку
    FIRST_NAME_INPUT = (By.ID, "first-name")
    LAST_NAME_INPUT = (By.ID, "last-name")
    POSTAL_CODE_INPUT = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, "[data-test='error']")

    # Крок 2: огляд замовлення
    ITEM_NAMES = (By.CLASS_NAME, "inventory_item_name")
    SUBTOTAL_LABEL = (By.CLASS_NAME, "summary_subtotal_label")
    FINISH_BUTTON = (By.ID, "finish")

    # Завершення
    COMPLETE_HEADER = (By.CLASS_NAME, "complete-header")
    BACK_HOME_BUTTON = (By.ID, "back-to-products")

    @allure.step("Користувач заповнює форму доставки: {first_name} {last_name}, {postal_code}")
    def fill_shipping_info(self, first_name: str, last_name: str,
                           postal_code: str) -> "CheckoutPage":
        self.type_text(self.FIRST_NAME_INPUT, first_name)
        self.type_text(self.LAST_NAME_INPUT, last_name)
        self.type_text(self.POSTAL_CODE_INPUT, postal_code)
        return self

    @allure.step("Користувач натискає кнопку «Continue»")
    def click_continue(self) -> None:
        self.click(self.CONTINUE_BUTTON)

    @allure.step("Отримання тексту помилки у формі доставки")
    def get_error_message(self) -> str:
        return self.get_text(self.ERROR_MESSAGE)

    @allure.step("Отримання назв товарів на сторінці огляду замовлення")
    def get_overview_item_names(self) -> list[str]:
        return self.get_texts(self.ITEM_NAMES)

    @allure.step("Отримання суми замовлення без податку")
    def get_subtotal(self) -> float:
        text = self.get_text(self.SUBTOTAL_LABEL)  # "Item total: $29.99"
        return float(text.split("$")[1])

    @allure.step("Користувач натискає кнопку «Finish»")
    def click_finish(self) -> None:
        self.click(self.FINISH_BUTTON)

    @allure.step("Отримання фінального повідомлення про замовлення")
    def get_complete_message(self) -> str:
        return self.get_text(self.COMPLETE_HEADER)
