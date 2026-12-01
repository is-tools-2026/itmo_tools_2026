"""
Модуль вузовской кофейни.

Содержит функции для работы с меню, заказами, скидками и бонусами.

ВАЖНО: в одних функциях есть обработка ошибок, в других — нет.
Твоя задача — написать тесты, которые это выявят.
А потом — исправить то, что нашёл.

Удачи! Она тебе понадобится. 🍀
"""

# Меню кофейни: название -> цена
# Любимый кофе лектора - Латте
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

# Скидки: код -> процент
# Скидка для преподов больше, чем для студентов.
# Это не баг, это мотивация хорошо учиться.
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
        TypeError: если название не строка
        ValueError: если напитка нет в меню

    Здесь всё честно: нет напитка — нет цены.
    """
    if not isinstance(drink_name, str):
        raise TypeError("Название напитка должно быть строкой")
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
        TypeError: если количество не int или цена не число
        ValueError: если количество или цена отрицательные
    """
    if type(quantity) is not int:
        raise TypeError("Количество должно быть целым числом")
    if type(price) not in (int, float):
        raise TypeError("Цена должна быть числом")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    return quantity * price


# ============================================================
# ФУНКЦИЯ 2. Возвращает самый дорогой напиток в мен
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
        raise ValueError("Меню пустое")
    name = max(MENU, key=MENU.get)
    return name, MENU[name]


# ============================================================
# ФУНКЦИЯ 3. Генерация пароля от wifi
# ============================================================

def generate_wifi_password(length=8):
    """
    Генерирует пароль для Wi-Fi кофейни. Условие: длина 8 символов,
    может состоять только из латинских букв и цифр,
    минимум одна заглавная буква,
    минимум одна строчная буква,
    минимум одна цифра.

    Args:
        length (int): длина пароля

    Returns:
        str: пароль от wifi

    Raises:
        TypeError: если length не целое число
        ValueError: если length меньше 8
    """
    if type(length) is not int:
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
        TypeError: если название не строка или количество не int
        ValueError: если название пустое / нет в меню или количество отрицательное
    """
    if not isinstance(drink_name, str):
        raise TypeError("Название напитка должно быть строкой")
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")
    if drink_name not in MENU:
        raise ValueError("Напитка нет в меню")
    if type(quantity) is not int:
        raise TypeError("Количество должно быть целым числом")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")

    total = calculate_order_total(quantity, get_price(drink_name))

    return (
        f"Чек CampusCoffee\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб.\n"
    )


# ============================================================
# ФУНКЦИЯ 5. Применение скидки
# ============================================================

def apply_discount(total, discount_code):
    """
    Применяет скидку к сумме заказа.

    Args:
        total (int | float): сумма до скидки
        discount_code (str): код из DISCOUNTS

    Returns:
        float: сумма после скидки

    Raises:
        TypeError: если total не число или код не строка
        ValueError: если сумма отрицательная или кода нет в справочнике
    """
    if type(total) not in (int, float):
        raise TypeError("Сумма должна быть числом")
    if not isinstance(discount_code, str):
        raise TypeError("Код скидки должен быть строкой")
    if total < 0:
        raise ValueError("Сумма не может быть отрицательной")
    if discount_code not in DISCOUNTS:
        raise ValueError(f"Промокод '{discount_code}' не найден")
    percent = DISCOUNTS[discount_code]
    return total * (1 - percent / 100)
