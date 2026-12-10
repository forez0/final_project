"""Базовий клас для всіх Page Object.

Містить обгортки над стандартними методами Selenium. Усі пошуки та
взаємодії виконуються через WebDriverWait (явні очікування), time.sleep()
не використовується.
"""
import allure
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import Config


class BasePage:

    def __init__(self, driver: WebDriver, timeout: int = Config.TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url: str) -> None:
        with allure.step(f"Відкриття сторінки {url}"):
            self.driver.get(url)

    def find(self, locator: tuple) -> WebElement:
        """Пошук видимого елемента з явним очікуванням."""
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: tuple) -> list[WebElement]:
        return self.wait.until(EC.visibility_of_all_elements_located(locator))

    def click(self, locator: tuple) -> None:
        """Натискання після очікування клікабельності елемента."""
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type_text(self, locator: tuple, text: str) -> None:
        element = self.find(locator)
        element.clear()
        element.send_keys(text)

    def get_text(self, locator: tuple) -> str:
        return self.find(locator).text

    def get_texts(self, locator: tuple) -> list[str]:
        return [element.text for element in self.find_all(locator)]

    def is_visible(self, locator: tuple) -> bool:
        try:
            self.find(locator)
            return True
        except Exception:
            return False

    def is_not_present(self, locator: tuple) -> bool:
        """Очікування, що елемент зник або відсутній на сторінці."""
        return self.wait.until(EC.invisibility_of_element_located(locator))

    def select_by_value(self, locator: tuple, value: str) -> None:
        Select(self.find(locator)).select_by_value(value)

    def wait_for_url_contains(self, part: str) -> bool:
        return self.wait.until(EC.url_contains(part))

    @property
    def current_url(self) -> str:
        return self.driver.current_url
