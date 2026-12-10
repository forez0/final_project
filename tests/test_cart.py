import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage


@allure.epic("TechStore")
@allure.feature("Кошик та оформлення")
class TestCart:

    @allure.story("Керування кошиком")
    @allure.title("Видалення товару зі сторінки кошика")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_remove_item_from_cart(self, logged_in_driver):
        item = "Sauce Labs Bolt T-Shirt"
        inventory_page = InventoryPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)

        inventory_page.add_to_cart(item).go_to_cart()
        assert cart_page.has_item(item)
        cart_page.remove_item(item)
        with allure.step("Перевірка, що кошик порожній"):
            assert cart_page.get_item_names() == []

    @allure.story("Валідація форми доставки")
    @allure.title("Оформлення з порожнім ім'ям показує помилку")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_checkout_requires_first_name(self, logged_in_driver):
        inventory_page = InventoryPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)

        inventory_page.add_to_cart("Sauce Labs Backpack").go_to_cart()
        cart_page.click_checkout()
        checkout_page.click_continue()
        with allure.step("Перевірка повідомлення «First Name is required»"):
            assert "First Name is required" in checkout_page.get_error_message()
