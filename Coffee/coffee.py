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

    Args:
        drink_name (str): название напитка

    Returns:
        int: цена напитка

    Raises:
        ValueError: если напитка нет в меню
    """
    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]


# ============================================================
# ФУНКЦИЯ 1. Вычисляет стоимость заказа
# ============================================================

def calculate_order_total(quantity, price):
    """
    Вычисляет стоимость заказа.

    Args:
        quantity (int): количество напитков
        price (int | float): цена одного напитка

    Returns:
        int | float: итоговая стоимость

    Raises:
        TypeError: если количество не целое число или цена не число
        ValueError: если количество или цена <= 0
    """
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise TypeError("Количество напитков должно быть целым числом")
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise TypeError("Цена напитка должна быть числом")
    if quantity <= 0:
        raise ValueError("Количество напитков должно быть больше нуля")
    if price <= 0:
        raise ValueError("Цена напитка должна быть больше нуля")

    return quantity * price


# ============================================================
# ФУНКЦИЯ 2. Возвращает самый дорогой напиток в меню
# ============================================================

def get_most_expensive_drink():
    """
    Возвращает самый дорогой напиток в меню.

    Returns:
        tuple: (название, цена)

    Raises:
        ValueError: если меню пустое
    """
    if not MENU:
        raise ValueError("Меню кофейни пусто")
    name = max(MENU, key=MENU.get)
    return name, MENU[name]


# ============================================================
# ФУНКЦИЯ 3. Генерация пароля от wifi
# ============================================================

def generate_wifi_password(length=8):
    """
    Генерирует пароль для Wi-Fi кофейни. Условие: длина не менее 8 символов,
    может состоять только из латинских букв и цифр,
    минимум одна заглавная буква,
    минимум одна строчная буква,
    минимум одна цифра.

    Args:
        length (int): длина пароля

    Returns:
        str: пароль от wifi

    Raises:
        TypeError: если длина не является целым числом
        ValueError: если длина меньше 8 символов
    """
    if not isinstance(length, int) or isinstance(length, bool):
        raise TypeError("Длина пароля должна быть целым числом")
    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    all_chars = string.ascii_letters + string.digits
    remaining = "".join(random.choice(all_chars) for _ in range(length - 3))

    password = lowercase + uppercase + digit + remaining
    password_list = list(password)
    random.shuffle(password_list)
    return "".join(password_list)


# ============================================================
# ФУНКЦИЯ 4. Вывод чека
# ============================================================

def format_receipt(drink_name, quantity):
    """
    Формирует текст чека.

    Args:
        drink_name (str): название напитка
        quantity (int): количество

    Returns:
        str: текст чека

    Raises:
        TypeError: если название не строка или количество не целое число
        ValueError: если название пустое, напитка нет в меню или количество <= 0
    """
    if not isinstance(drink_name, str):
        raise TypeError("Название напитка должно быть строкой")
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise TypeError("Количество должно быть целым числом")
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")
    if drink_name not in MENU:
        raise ValueError("Напитка нет в меню")
    if quantity <= 0:
        raise ValueError("Количество должно быть больше нуля")

    total = get_price(drink_name) * quantity

    return (
        f"\n---Чек Coffee---\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб.\n"
    )


if __name__ == "__main__":
    print(get_price("latte"))
    print(calculate_order_total(5, get_price("latte")))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt("latte", 1))