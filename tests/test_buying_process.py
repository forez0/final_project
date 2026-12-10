import allure
import pytest

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import Users
from utils.data_generator import DataGenerator


@allure.epic("TechStore")
@allure.feature("Оформлення покупки")
class TestBuyingProcess:

    @allure.story("Повний цикл покупки одного товару")
    @allure.title("E2E: покупка «Sauce Labs Backpack» від входу до підтвердження")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.e2e
    @pytest.mark.smoke
    def test_buy_single_item(self, driver):
        item = "Sauce Labs Backpack"
        login_page = LoginPage(driver)
        inventory_page = InventoryPage(driver)
        cart_page = CartPage(driver)
        checkout_page = CheckoutPage(driver)

        login_page.open().login(Users.STANDARD, Users.PASSWORD)
        assert inventory_page.is_opened(), "Сторінка товарів не відкрилась"

        inventory_page.add_to_cart(item)
        assert inventory_page.get_cart_count() == 1
        inventory_page.go_to_cart()

        assert cart_page.is_opened()
        assert cart_page.has_item(item), f"Товару «{item}» немає в кошику"
        cart_page.click_checkout()

        info = DataGenerator.shipping_info()
        checkout_page.fill_shipping_info(**info).click_continue()
        checkout_page.click_finish()

        with allure.step("Перевірка фінального повідомлення"):
            assert checkout_page.get_complete_message() == "Thank you for your order!"

    @allure.story("Покупка кількох товарів")
    @allure.title("E2E: покупка двох товарів з перевіркою суми замовлення")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.e2e
    def test_buy_multiple_items(self, logged_in_driver):
        items = ["Sauce Labs Backpack", "Sauce Labs Bike Light"]
        inventory_page = InventoryPage(logged_in_driver)
        cart_page = CartPage(logged_in_driver)
        checkout_page = CheckoutPage(logged_in_driver)

        prices = dict(zip(inventory_page.get_item_names(),
                          inventory_page.get_item_prices()))
        for item in items:
            inventory_page.add_to_cart(item)
        assert inventory_page.get_cart_count() == len(items)

        inventory_page.go_to_cart()
        assert sorted(cart_page.get_item_names()) == sorted(items)
        cart_page.click_checkout()

        checkout_page.fill_shipping_info(**DataGenerator.shipping_info()).click_continue()
        expected_total = round(sum(prices[item] for item in items), 2)
        with allure.step(f"Перевірка суми замовлення: ${expected_total}"):
            assert checkout_page.get_subtotal() == expected_total
        checkout_page.click_finish()

        with allure.step("Перевірка фінального повідомлення"):
            assert checkout_page.get_complete_message() == "Thank you for your order!"
