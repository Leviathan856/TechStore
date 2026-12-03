"""Module for generating dynamic random test data for E2E tests."""

import random
import string

FIRST_NAMES = [
    "Anastasiia",
    "Oleksandr",
    "Bohdan",
    "Kateryna",
    "Dmytro",
    "Yuliia",
    "Maksym",
    "Anna",
    "Taras",
    "Iryna",
]

LAST_NAMES = [
    "Kasperska",
    "Shevchenko",
    "Kovalenko",
    "Bondarenko",
    "Boyko",
    "Tkachenko",
    "Kravchenko",
    "Melnyk",
    "Moroz",
    "Savchenko",
]


def generate_first_name() -> str:
    """Генерує випадкове ім'я клієнта."""
    return random.choice(FIRST_NAMES)


def generate_last_name() -> str:
    """Генерує випадкове прізвище клієнта."""
    return random.choice(LAST_NAMES)


def generate_postal_code() -> str:
    """Генерує випадковий 5-значний поштовий індекс."""
    return str(random.randint(10000, 99999))


def generate_email(first_name: str = None, last_name: str = None) -> str:
    """Генерує унікальну адресу електронної пошти."""
    fn = (first_name or generate_first_name()).lower()
    ln = (last_name or generate_last_name()).lower()
    suffix = "".join(random.choices(string.digits, k=4))
    return f"{fn}.{ln}{suffix}@example.com"


def generate_user_data() -> dict:
    """Повертає словник із повним набором тестових даних користувача."""
    first_name = generate_first_name()
    last_name = generate_last_name()
    return {
        "first_name": first_name,
        "last_name": last_name,
        "postal_code": generate_postal_code(),
        "email": generate_email(first_name, last_name),
    }
