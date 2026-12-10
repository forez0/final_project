"""Fixture Manager: налаштування та завершення роботи WebDriver."""
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage
from utils.config import Config, Users


def _chrome_options() -> webdriver.ChromeOptions:
    options = webdriver.ChromeOptions()
    if Config.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument(f"--window-size={Config.WINDOW_SIZE}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--incognito")
    if Config.CHROME_BINARY:
        options.binary_location = Config.CHROME_BINARY
    # Вимикаємо спливаюче вікно Chrome «Змініть пароль» (Password Leak Detection),
    # яке з'являється після входу з паролем secret_sauce і блокує кліки.
    options.add_experimental_option("prefs", {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False,
    })
    return options


def _firefox_options() -> webdriver.FirefoxOptions:
    options = webdriver.FirefoxOptions()
    if Config.HEADLESS:
        options.add_argument("-headless")
    return options


@pytest.fixture
def driver():
    """Створює браузер перед тестом і закриває його після тесту."""
    with allure.step(f"Запуск браузера {Config.BROWSER}"):
        if Config.BROWSER == "firefox":
            web_driver = webdriver.Firefox(options=_firefox_options())
            web_driver.set_window_size(*map(int, Config.WINDOW_SIZE.split(",")))
        else:
            service = ChromeService(executable_path=Config.CHROMEDRIVER_PATH)
            web_driver = webdriver.Chrome(service=service, options=_chrome_options())
    yield web_driver
    with allure.step("Закриття браузера"):
        web_driver.quit()


@pytest.fixture
def logged_in_driver(driver):
    """Браузер з уже виконаним входом стандартного користувача."""
    LoginPage(driver).open().login(Users.STANDARD, Users.PASSWORD)
    assert InventoryPage(driver).is_opened(), "Вхід не виконано"
    return driver


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Прикладає скріншот до Allure-звіту, якщо тест упав."""
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed:
        web_driver = item.funcargs.get("driver")
        if web_driver is not None:
            allure.attach(
                web_driver.get_screenshot_as_png(),
                name="Скріншот при падінні",
                attachment_type=allure.attachment_type.PNG,
            )
