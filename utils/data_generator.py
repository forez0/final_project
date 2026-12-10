"""Допоміжні методи для генерації тестових даних."""
import random
import string

from faker import Faker

fake = Faker()


class DataGenerator:

    @staticmethod
    def random_string(length: int = 8) -> str:
        return "".join(random.choices(string.ascii_lowercase, k=length))

    @staticmethod
    def random_email(domain: str = "test.com") -> str:
        return f"user_{DataGenerator.random_string()}@{domain}"

    @staticmethod
    def random_first_name() -> str:
        return fake.first_name()

    @staticmethod
    def random_last_name() -> str:
        return fake.last_name()

    @staticmethod
    def random_postal_code() -> str:
        return fake.postcode()

    @staticmethod
    def shipping_info() -> dict:
        """Повний набір даних для форми доставки."""
        return {
            "first_name": DataGenerator.random_first_name(),
            "last_name": DataGenerator.random_last_name(),
            "postal_code": DataGenerator.random_postal_code(),
        }
