import allure
import pytest

from pages.inventory_page import InventoryPage


@allure.epic("TechStore")
@allure.feature("Каталог товарів")
class TestInventory:

    @allure.story("Сортування")
    @allure.title("Сортування товарів за ціною: від найдешевшого")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_sort_by_price_low_to_high(self, logged_in_driver):
        page = InventoryPage(logged_in_driver)
        page.sort_by(InventoryPage.SORT_PRICE_ASC)
        prices = page.get_item_prices()
        with allure.step("Перевірка, що ціни відсортовано за зростанням"):
            assert prices == sorted(prices)

    @allure.story("Сортування")
    @allure.title("Сортування товарів за назвою: Z → A")
    @allure.severity(allure.severity_level.NORMAL)
    @pytest.mark.regression
    def test_sort_by_name_z_to_a(self, logged_in_driver):
        page = InventoryPage(logged_in_driver)
        page.sort_by(InventoryPage.SORT_NAME_DESC)
        names = page.get_item_names()
        with allure.step("Перевірка, що назви відсортовано у зворотному порядку"):
            assert names == sorted(names, reverse=True)

    @allure.story("Лічильник кошика")
    @allure.title("Додавання та видалення товару змінює лічильник кошика")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.smoke
    def test_cart_badge_add_and_remove(self, logged_in_driver):
        page = InventoryPage(logged_in_driver)
        page.add_to_cart("Sauce Labs Backpack").add_to_cart("Sauce Labs Onesie")
        with allure.step("Перевірка, що в кошику 2 товари"):
            assert page.get_cart_count() == 2
        page.remove_from_cart("Sauce Labs Backpack")
        with allure.step("Перевірка, що в кошику 1 товар"):
            assert page.get_cart_count() == 1
