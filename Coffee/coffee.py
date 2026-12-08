
"""Модуль вузовской кофейни CampusCoffee."""

import random
import string
import math


MENU = {
    "espresso": 150,
    "capuccino": 250,
    "latte": 280,
    "americano": 200,
    "tea": 120,
    "hot_chocolate": 220,
}

DISCOUNTS = {
    "STUDENT10": 10,
    "TEACHER15": 15,
    "HAPPY_HOUR": 20,
    "FIRST_ORDER": 5,
}


def get_price(drink_name):
    """Возвращает цену напитка."""

    if not isinstance(drink_name, str) or drink_name not in MENU:
        raise ValueError(
            f"Напиток '{drink_name}' не найден в меню"
        )

    return MENU[drink_name]


def calculate_order_total(quantity, price):
    """Вычисляет итоговую стоимость заказа."""

    if type(quantity) is not int or quantity < 0:
        raise ValueError(
            "Количество должно быть целым неотрицательным числом"
        )

    if (
        type(price) not in (int, float)
        or price < 0
        or (isinstance(price, float) and not math.isfinite(price))
    ):
        raise ValueError(
            "Цена должна быть конечным неотрицательным числом"
        )

    return quantity * price


def get_most_expensive_drink():
    """Возвращает самый дорогой напиток."""

    if not MENU:
        raise ValueError("Меню пустое")

    name = max(MENU, key=MENU.get)

    return name, MENU[name]


def generate_wifi_password(length=8):
    """Генерирует пароль для Wi-Fi."""

    if type(length) is not int or length < 8:
        raise ValueError(
            "Длина пароля должна быть целым числом не меньше 8"
        )

    rng = random.SystemRandom()

    chars = [
        rng.choice(string.ascii_lowercase),
        rng.choice(string.ascii_uppercase),
        rng.choice(string.digits),
    ]

    all_chars = string.ascii_letters + string.digits

    chars.extend(
        rng.choice(all_chars)
        for _ in range(length - 3)
    )

    rng.shuffle(chars)

    return ''.join(chars)


def format_receipt(drink_name, quantity):
    """Формирует текст чека."""

    total = calculate_order_total(
        quantity, get_price(drink_name)
    )

    return (
        f"\n---Чек CampusCoffee---\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб.\n"
    )


if __name__ == "__main__":
    print(get_price("latte"))
    print(calculate_order_total(5, 280))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt("latte", 1))
