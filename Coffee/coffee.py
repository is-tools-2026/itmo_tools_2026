
"""
Модуль вузовской кофейни CampusCoffee.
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


# Цена напитка
def get_price(drink_name):
    if not isinstance(drink_name, str):
        raise ValueError("Название напитка должно быть строкой")

    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")

    return MENU[drink_name]


# Вычисление стоимости заказа
def calculate_order_total(quantity, price):
    if type(quantity) is not int:
        raise ValueError("Количество должно быть целым числом")

    if type(price) not in (int, float):
        raise ValueError("Цена должна быть числом")

    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")

    if price < 0:
        raise ValueError("Цена не может быть отрицательной")

    return quantity * price


# Самый дорогой напиток
def get_most_expensive_drink():
    if not MENU:
        raise ValueError("Меню пустое")

    name = max(MENU, key=MENU.get)

    return name, MENU[name]


# Генерация пароля Wi-Fi
def generate_wifi_password(length=8):
    if type(length) is not int:
        raise ValueError("Длина пароля должна быть целым числом")

    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    all_chars = string.ascii_letters + string.digits

    remaining = ''.join(
        random.choice(all_chars) for _ in range(length - 3)
    )

    password = lowercase + uppercase + digit + remaining

    password_list = list(password)
    random.shuffle(password_list)

    return ''.join(password_list)


# Формирование чека
def format_receipt(drink_name, quantity):
    price = get_price(drink_name)
    total = calculate_order_total(quantity, price)

    return (
        f"Чек CampusCoffee\n"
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
