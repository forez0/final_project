import allure
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import Users
from utils.data_generator import DataGenerator


@allure.epic("TechStore")
@allure.feature("Авторизація")
class TestLogin:

    @allure.story("Успішний вхід")
    @allure.title("Вхід стандартного користувача з коректними даними")
    @allure.severity(allure.severity_level.BLOCKER)
    @pytest.mark.smoke
    def test_successful_login(self, driver):
        LoginPage(driver).open().login(Users.STANDARD, Users.PASSWORD)
        with allure.step("Перевірка, що відкрито сторінку «Products»"):
            assert InventoryPage(driver).is_opened()

    @allure.story("Негативні сценарії входу")
    @allure.title("Заблокований користувач не може увійти")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_locked_out_user(self, driver):
        login_page = LoginPage(driver)
        login_page.open().login(Users.LOCKED_OUT, Users.PASSWORD)
        with allure.step("Перевірка повідомлення про блокування"):
            assert "Sorry, this user has been locked out" in login_page.get_error_message()

    @allure.story("Негативні сценарії входу")
    @allure.title("Вхід з неправильним паролем")
    @allure.severity(allure.severity_level.CRITICAL)
    @pytest.mark.regression
    def test_invalid_password(self, driver):
        login_page = LoginPage(driver)
        login_page.open().login(Users.STANDARD, DataGenerator.random_string(12))
        with allure.step("Перевірка повідомлення про невірні дані"):
            assert "Username and password do not match" in login_page.get_error_message()
