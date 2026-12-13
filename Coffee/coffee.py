
"""
Модуль вузовской кофейни.

Содержит функции для работы с меню, заказами, скидками и бонусами.
"""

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


# ============================================================
# ПРИМЕР. Цена напитка
# ============================================================

def get_price(drink_name):
    """
    Возвращает цену напитка по его названию.
    """
    if not isinstance(drink_name, str):
        raise ValueError("Название напитка должно быть строкой")

    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")

    return MENU[drink_name]


# ============================================================
# ФУНКЦИЯ 1. Вычисляет стоимость заказа
# ============================================================

def calculate_order_total(quantity, price):
    """
    Вычисляет стоимость заказа.
    """
    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise TypeError("Количество должно быть целым числом")

    if isinstance(price, bool) or not isinstance(price, int):
        raise TypeError("Цена должна быть целым числом")

    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")

    if price < 0:
        raise ValueError("Цена не может быть отрицательной")

    return quantity * price


# ============================================================
# ФУНКЦИЯ 2. Возвращает самый дорогой напиток в меню
# ============================================================

def get_most_expensive_drink():
    """
    Возвращает самый дорогой напиток в меню.
    """
    if not MENU:
        raise ValueError("Меню пустое")

    name = max(MENU, key=MENU.get)
    return name, MENU[name]


# ============================================================
# ФУНКЦИЯ 3. Генерация пароля от wifi
# ============================================================

def generate_wifi_password(length=8):
    """
    Генерирует пароль для Wi-Fi кофейни.
    """
    if isinstance(length, bool) or not isinstance(length, int):
        raise TypeError("Длина пароля должна быть целым числом")

    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    all_chars = string.ascii_letters + string.digits
    remaining = ''.join(random.choice(all_chars) for _ in range(length - 3))

    password = lowercase + uppercase + digit + remaining
    password_list = list(password)
    random.shuffle(password_list)

    return ''.join(password_list)


# ============================================================
# ФУНКЦИЯ 4. Вывод чека
# ============================================================

def format_receipt(drink_name, quantity):
    """
    Формирует текст чека.
    """
    if not isinstance(drink_name, str):
        raise ValueError("Название напитка должно быть строкой")

    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")

    if isinstance(quantity, bool) or not isinstance(quantity, int):
        raise TypeError("Количество должно быть целым числом")

    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")

    price = get_price(drink_name)
    total = calculate_order_total(quantity, price)

    return (
        f"Чек CampusCoffee\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб."
    )
