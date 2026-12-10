"""Глобальні налаштування фреймворку.

Значення можна перевизначити змінними середовища, щоб запускати тести
локально, у Docker чи в Jenkins без зміни коду.
"""
import os


class Config:
    BASE_URL = os.getenv("BASE_URL", "https://www.saucedemo.com/")
    BROWSER = os.getenv("BROWSER", "chrome")
    HEADLESS = os.getenv("HEADLESS", "false").lower() == "true"
    TIMEOUT = int(os.getenv("TIMEOUT", "10"))
    WINDOW_SIZE = os.getenv("WINDOW_SIZE", "1920,1080")
    # Необов'язкові шляхи (потрібні в Docker, де встановлено Chromium)
    CHROME_BINARY = os.getenv("CHROME_BINARY")
    CHROMEDRIVER_PATH = os.getenv("CHROMEDRIVER_PATH")


class Users:
    """Тестові облікові записи Swag Labs (публічні, вказані на сторінці входу)."""

    PASSWORD = "secret_sauce"
    STANDARD = "standard_user"
    LOCKED_OUT = "locked_out_user"
