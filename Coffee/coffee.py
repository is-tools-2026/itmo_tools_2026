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


def _is_valid_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def get_price(drink_name):
    """
    Возвращает цену напитка по его названию.
    """
    if not isinstance(drink_name, str) or drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]


def calculate_order_total(quantity, price):
    """
    Вычисляет стоимость заказа.

    """
    if not _is_valid_int(quantity) or not _is_valid_int(price):
        raise ValueError("Количество и цена должны быть целыми числами")
    if quantity < 0 or price < 0:
        raise ValueError("Количество и цена не могут быть отрицательными")
=======

    Args:
        quantity (int): количество напитков
        price (int): цена одного напитка

    Returns:
        int: итоговая стоимость

    Raises:
        TypeError: если quantity или price не целые числа
        ValueError: если quantity или price отрицательные
    """
    for value in (quantity, price):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Количество и цена должны быть целыми числами")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
>>>>>>> 7c34b80 (Add unit tests for coffee.py and fix input validation)
    return quantity * price


def get_most_expensive_drink():
    """
    Возвращает самый дорогой напиток в меню.
    """
    if not MENU:
        raise ValueError("Меню пусто")
    name = max(MENU, key=MENU.get)
    return name, MENU[name]


def generate_wifi_password(length=8):
    """

    """
    if not _is_valid_int(length):
        raise ValueError("Длина пароля должна быть целым числом")
=======
    Генерирует пароль для Wi-Fi кофейни. Условие: длина 8 символов,
    может состоять только из латинских букв и цифр, 
    минимум одна заглавная буква, 
    минимум одна строчная буква, 
    минимум одна цифра.  
    
    Args:
        length (int): длина пароля
    
    Returns:
        string: пароль от wifi

    Raises:
        TypeError: если length не целое число
        ValueError: если length меньше 8
    """
    if not isinstance(length, int) or isinstance(length, bool):
        raise TypeError("Длина пароля должна быть целым числом")
>>>>>>> 7c34b80 (Add unit tests for coffee.py and fix input validation)
    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)

    all_chars = string.ascii_letters + string.digits
    remaining = "".join(random.choice(all_chars) for _ in range(length - 3))

    password_list = list(lowercase + uppercase + digit + remaining)
    random.shuffle(password_list)
    return "".join(password_list)


def format_receipt(drink_name, quantity):
    """
    Формирует текст чека.
<<<<<<< HEAD
=======
    
    Формат:
        Чек CampusCoffee
        Напиток: <название>
        Количество: <число>
        Итого: <число> руб.

    Args:
        drink_name (str): название напитка
        quantity (int): количество

    Returns:
        str: текст чека

    Raises:
        ValueError: если название пустое, напитка нет в меню
                    или количество отрицательное
        TypeError: если quantity не целое число
>>>>>>> 7c34b80 (Add unit tests for coffee.py and fix input validation)
    """
    if not isinstance(drink_name, str) or not drink_name:
        raise ValueError("Название напитка не может быть пустым")

    if drink_name not in MENU:
        raise ValueError("Напитка нет в меню")
    if not _is_valid_int(quantity):
        raise ValueError("Количество должно быть целым числом")
    if quantity <= 0:
        raise ValueError("Количество должно быть больше нуля")

    total = calculate_order_total(quantity, get_price(drink_name))

    price = get_price(drink_name)  # ValueError, если напитка нет в меню
    total = calculate_order_total(quantity, price)  # TypeError / ValueError


    return (
        f"Чек CampusCoffee\n"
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


    )  # Подсказка: для теста подойдет регулярное выражение


if __name__ == "__main__":
    print(get_price("latte"))
    print(calculate_order_total(5, get_price("latte")))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt("latte", 1))

