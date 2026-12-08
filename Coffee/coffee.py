"""Модуль вузовской кофейни.
Содержит функции для работы с меню, заказами, скидками и бонусами.
ИСПРАВЛЕННАЯ ВЕРСИЯ (баги устранены, добавлена обработка ошибок).
"""

# Меню кофейни: название -> цена
# Любимый кофе лектора - Латте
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

# ============================================================
# ФУНКЦИЯ 0. Цена напитка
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
<<<<<<< HEAD
<<<<<<< HEAD
    if not isinstance(drink_name, str):
        raise ValueError("Название напитка должно быть строкой")
    if drink_name not in MENU:
=======
    if not isinstance(drink_name, str) or drink_name not in MENU:
>>>>>>> origin
=======
    if not isinstance(drink_name, str) or drink_name not in MENU:
=======
    if not isinstance(drink_name, str):
        raise ValueError("Название напитка должно быть строкой")
    if drink_name not in MENU:
>>>>>>> test_558712
>>>>>>> main
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]

# ============================================================
# ФУНКЦИЯ 1. Стоимость заказа (ИСПРАВЛЕНО)
# ============================================================
def calculate_order_total(quantity, price):
    """
    Вычисляет стоимость заказа с проверкой входных данных.
    Args:
        quantity (int): количество напитков
        price (int): цена одного напитка
    Returns:
        int: итоговая стоимость
<<<<<<< HEAD
<<<<<<< HEAD
    Raises:
        ValueError: если входные данные некорректны
    """
    # Строгая проверка типа (исключаем bool, который является подклассом int)
    if type(quantity) is not int or type(price) is not int:
        raise ValueError("Количество и цена должны быть целыми числами")
    
=======
=======
>>>>>>> main

    Raises:
        TypeError: если quantity или price не целые числа
        ValueError: если quantity или price отрицательные
    """
    for value in (quantity, price):
        if not isinstance(value, int) or isinstance(value, bool):
            raise TypeError("Количество и цена должны быть целыми числами")
<<<<<<< HEAD
>>>>>>> origin
=======
=======
    Raises:
        ValueError: если входные данные некорректны
    """
    # Строгая проверка типа (исключаем bool, который является подклассом int)
    if type(quantity) is not int or type(price) is not int:
        raise ValueError("Количество и цена должны быть целыми числами")
    
>>>>>>> test_558712
>>>>>>> main
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
<<<<<<< HEAD
<<<<<<< HEAD
        
=======
>>>>>>> origin
=======
=======
        
>>>>>>> test_558712
>>>>>>> main
    return quantity * price

# ============================================================
# ФУНКЦИЯ 2. Самый дорогой напиток (ИСПРАВЛЕНО)
# ============================================================
def get_most_expensive_drink():
    """
    Возвращает самый дорогой напиток в меню.
    Returns:
        tuple: (название, цена)
    """
<<<<<<< HEAD
<<<<<<< HEAD
    name = max(MENU, key=MENU.get)  # ИСПРАВЛЕНО: было min()
=======
    name = max(MENU, key=MENU.get)
>>>>>>> origin
=======
    name = max(MENU, key=MENU.get)
=======
    name = max(MENU, key=MENU.get)  # ИСПРАВЛЕНО: было min()
>>>>>>> test_558712
>>>>>>> main
    return name, MENU[name]

# ============================================================
# ФУНКЦИЯ 3. Генерация пароля (ИСПРАВЛЕНО)
# ============================================================
def generate_wifi_password(length=8):
    """
<<<<<<< HEAD
<<<<<<< HEAD
    Генерирует пароль для Wi-Fi кофейни.
    Условие: минимум 8 символов, только латинские буквы и цифры,
    минимум одна заглавная, одна строчная и одна цифра.
    """
    if type(length) is not int:
        raise ValueError("Длина пароля должна быть целым числом")
=======
=======
>>>>>>> main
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
<<<<<<< HEAD
>>>>>>> origin
=======
=======
    Генерирует пароль для Wi-Fi кофейни.
    Условие: минимум 8 символов, только латинские буквы и цифры,
    минимум одна заглавная, одна строчная и одна цифра.
    """
    if type(length) is not int:
        raise ValueError("Длина пароля должна быть целым числом")
>>>>>>> test_558712
>>>>>>> main
    if length < 8:
        raise ValueError("Длина пароля должна быть не меньше 8 символов")

    # Гарантируем наличие нужных типов символов
    password_list = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits)
    ]
    
    # Добавляем остальные случайные символы
    all_chars = string.ascii_letters + string.digits
    for _ in range(length - 3):
        password_list.append(random.choice(all_chars))
        
    # Перемешиваем, чтобы обязательные символы не стояли в начале
    random.shuffle(password_list)
    return ''.join(password_list)

# ============================================================
# ФУНКЦИЯ 4. Чек (ИСПРАВЛЕНО)
# ============================================================
def format_receipt(drink_name, quantity):
    """
    Формирует текст чека с проверкой данных.
    Args:
        drink_name (str): название напитка
        quantity (int): количество
<<<<<<< HEAD
<<<<<<< HEAD
=======

    Returns:
        str: текст чека

    Raises:
        ValueError: если название пустое, напитка нет в меню
                    или количество отрицательное
        TypeError: если quantity не целое число
    """
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")
    price = get_price(drink_name)  # ValueError, если напитка нет в меню
    total = calculate_order_total(quantity, price)  # TypeError / ValueError
=======
>>>>>>> main
    Returns:
        str: текст чека
    Raises:
        ValueError: если данные некорректны
    """
    if drink_name is None or not drink_name:
        raise ValueError("Название напитка не может быть пустым или None")
    if drink_name not in MENU:
        raise ValueError("Напитка нет в меню")
        
    if type(quantity) is not int:
        raise ValueError("Количество должно быть целым числом")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")

    price = get_price(drink_name)
    total = price * quantity
<<<<<<< HEAD
=======

    Returns:
        str: текст чека

    Raises:
        ValueError: если название пустое, напитка нет в меню
                    или количество отрицательное
        TypeError: если quantity не целое число
    """
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")
    price = get_price(drink_name)  # ValueError, если напитка нет в меню
    total = calculate_order_total(quantity, price)  # TypeError / ValueError
>>>>>>> origin
=======
>>>>>>> test_558712
>>>>>>> main

    return (
        f"Чек CampusCoffee\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
<<<<<<< HEAD
<<<<<<< HEAD
=======
        f"Итого: {total} руб."
    )  # Подсказка: для теста подойдет регулярное выражение


if __name__ == "__main__":
    print(get_price("latte"))
    print(calculate_order_total(5, get_price("latte")))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt("latte", 1))
=======
>>>>>>> main
        f"Итого: {total} руб.\n"
    )

# ============================================================
# Блок для ручного запуска
# ============================================================
if __name__ == "__main__":
    print(get_price('latte'))
    print(calculate_order_total(5, 280))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt('latte', 1))
<<<<<<< HEAD
=======
        f"Итого: {total} руб."
    )  # Подсказка: для теста подойдет регулярное выражение


if __name__ == "__main__":
    print(get_price("latte"))
    print(calculate_order_total(5, get_price("latte")))
    print(get_most_expensive_drink())
    print(generate_wifi_password(8))
    print(format_receipt("latte", 1))
>>>>>>> origin
=======
>>>>>>> test_558712
>>>>>>> main
