"""Модуль вузовской кофейни.
Содержит функции для работы с меню, заказами, скидками и бонусами.
ИСПРАВЛЕННАЯ ВЕРСИЯ (баги устранены, добавлена обработка ошибок).
"""

import random
import string

MENU = {
    "espresso": 150,
    "capuccino": 250,
    "latte": 280,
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
    if not isinstance(drink_name, str):
        raise ValueError("Название напитка должно быть строкой")
    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]

def calculate_order_total(quantity, price):
    for value in (quantity, price):
        if type(value) is not int:
            raise ValueError("Количество и цена должны быть целыми числами")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    return quantity * price

def get_most_expensive_drink():
    name = max(MENU, key=MENU.get)
    return name, MENU[name]

def generate_wifi_password(length=8):
    if type(length) is not int:
        raise ValueError("Длина пароля должна быть целым числом")
    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    password_list = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits)
    ]
    all_chars = string.ascii_letters + string.digits
    for _ in range(length - 3):
        password_list.append(random.choice(all_chars))
    random.shuffle(password_list)
    return ''.join(password_list)

def format_receipt(drink_name, quantity):
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")
    price = get_price(drink_name)
    total = calculate_order_total(quantity, price)
    return (
        f"Чек Coffee\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб."
    )

if __name__ == "__main__":
    print(get_price("latte"))
    print(calculate_order_total(5, get_price("latte")))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt("latte", 1))
