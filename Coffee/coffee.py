
"""Модуль вузовской кофейни."""

import random
import string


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


def _require_int(value, name):
    """
    Проверяет, что value — целое число (bool не считается целым).

    Raises:
        TypeError: если value не int или является bool.
    """
    if isinstance(value, bool) or not isinstance(value, int):
        raise TypeError(
            f"Параметр '{name}' должен быть целым числом, "
            f"получено: {type(value).__name__}"
        )


def get_price(drink_name):
    """
    Возвращает цену напитка по его названию.

    Args:
        drink_name (str): название напитка.

    Returns:
        int: цена напитка.

    Raises:
        ValueError: если напитка нет в меню.
    """
    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")

    return MENU[drink_name]


def calculate_order_total(quantity, price):
    """
    Вычисляет стоимость заказа.

    Args:
        quantity (int): количество напитков (больше 0).
        price (int): цена одного напитка (больше 0).

    Returns:
        int: итоговая стоимость.

    Raises:
        TypeError: если quantity или price — не целые числа.
        ValueError: если quantity или price не больше нуля.
    """
    _require_int(quantity, "quantity")
    _require_int(price, "price")

    if quantity <= 0:
        raise ValueError("Количество должно быть больше нуля")

    if price <= 0:
        raise ValueError("Цена должна быть больше нуля")

    return quantity * price


def get_most_expensive_drink():
    """
    Возвращает самый дорогой напиток в меню.

    Returns:
        tuple: (название, цена).

    Raises:
        ValueError: если меню пусто.
    """
    if not MENU:
        raise ValueError("Меню пусто")

    name = max(MENU, key=MENU.get)

    return name, MENU[name]


def generate_wifi_password(length=8):
    """
    Генерирует пароль для Wi-Fi кофейни.

    Условие: длина не меньше 8 символов, только латинские буквы
    и цифры, минимум одна заглавная буква, одна строчная буква
    и одна цифра.

    Args:
        length (int): длина пароля (не меньше 8).

    Returns:
        str: пароль от Wi-Fi.

    Raises:
        TypeError: если length — не целое число.
        ValueError: если length меньше 8.
    """
    _require_int(length, "length")

    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    all_chars = string.ascii_letters + string.digits

    remaining = ''.join(
        random.choice(all_chars) for _ in range(length - 3)
    )

    password_list = list(lowercase + uppercase + digit + remaining)

    random.shuffle(password_list)

    return ''.join(password_list)


def format_receipt(drink_name, quantity):
    """
    Формирует текст чека.

    Формат:
        ---Чек Coffee---
        Напиток: <название>
        Количество: <число>
        Итого: <число> руб.

    Args:
        drink_name (str): название напитка.
        quantity (int): количество (больше 0).

    Returns:
        str: текст чека.

    Raises:
        ValueError: если название пустое, напитка нет в меню
                    или количество не больше нуля.
        TypeError: если quantity — не целое число.
    """
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")

    if drink_name not in MENU:
        raise ValueError("Напитка нет в меню")

    _require_int(quantity, "quantity")

    if quantity <= 0:
        raise ValueError("Количество должно быть больше нуля")

    total = calculate_order_total(quantity, get_price(drink_name))

    return (
        f"\n---Чек Coffee---\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб.\n"
    )


if __name__ == "__main__":
    print(get_price('latte'))
    print(calculate_order_total(5, get_price('latte')))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt('latte', 1))
