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
        ValueError: если напитка нет в меню
        
    Здесь всё честно: нет напитка — нет цены.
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
        quantity (str): напиток из меню
        price (int): цена одного напитка

    Returns:
        int: итоговая стоимость
    """
    
    if (quantity in MENU):
        menu_point = MENU[quantity]
        if (type(price) == float):
            raise TypeError("Цена данного товара не дробная")
        elif (type(price) == str):
            raise TypeError("Цена товара должна быть числом")
        elif (price) < 0:
            raise ValueError("Цена товара должна быть больше нуля")
    else:
        raise ValueError("Напитка нет в меню")
        
    
    return menu_point * price

# ============================================================
# ФУНКЦИЯ 2. Возвращает самый дорогой напиток в меню
# ============================================================

def get_most_expensive_drink():
    """
    Возвращает самый дорогой напиток в меню.

    Returns:
        tuple: (название, цена)
    """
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
        string: пароль от wifi

    """
    if (length):
        if (type(length) == float):
            raise TypeError("Длина пароля не может быть дробной")
        elif (type(length) == str):
            raise TypeError("Длина пароля должна быть числом")
        elif (length) < 8:
            raise ValueError("Длина пароля должна быть не меньше 8 символов")
        elif (length > 8):
            raise ValueError("Длина пароля должна быть не больше 8 символов")
    else:
        raise ValueError("Длина пароля должна быть не пустой")
        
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

def format_receipt(drink_names, quantities):
    """
    Формирует текст чека.
    
    Формат:
        Чек CampusCoffee
        Напиток: <названия>
        Количество: <количество определённых напитков>
        Итого: <число> руб.

    Args:
        drink_names (list[str]): название напитка
        quantity (list[int]): количество
        total (int): итоговая сумма

    Returns:
        str: текст чека
    """
    if (type(drink_names) != list) or (type(quantities) != list):
        raise TypeError("Неверный формат ввода")
    
    for i in drink_names:
        if i == None:
            raise ValueError("Мы ничего не продали, но печатаем чек о продаже? Круто 👍")
        
        if type(i) != str:
            raise TypeError("Название напитка должно быть строкой")
        
        if i == "":
            raise ValueError("Название напитка не может быть пустым")
        
        if (i not in MENU):
            raise ValueError("Напитка нет в меню")
        
    for i in quantities:
        if i == None:
            raise ValueError("Мы ничего не продали, но печатаем чек о продаже? Круто 👍")
        elif type(i) == str:
            raise TypeError("Количество должно быть числом")
        elif type(i) == bool or type(i) != int:
            raise TypeError("Количество должно быть целым числом")
        
        if i < 0:
            raise ValueError("Количество должно быть положительным")
        elif i == 0 :
            raise ValueError("Мы ничего не продали, но печатаем чек о продаже? Круто 👍")

    if (len(quantities) < len(drink_names) and len(drink_names) > 1):
        raise ValueError("Напитков заказано больше, чем пробито количество")
    elif (len(quantities) > len(drink_names) and len(quantities) > 1):
        raise ValueError("Количество напитков больше, чем заказано")

    for i in quantities:
        names_line = f", ".join(str(x) for x in drink_names)
        
    for i in quantities:
        x_line = ", ".join(str(x) for x in quantities)

    total = sum(get_price(n) * q for n, q in zip(drink_names, quantities))

    return (
        f"\n=== Чек CampusCoffee ===\n"
        f"Напиток: {names_line}\n"
        f"Количество: {x_line}\n"
        f"Итого: {total} руб.\n"
    )

# print(get_price('latte'))MENU['latte']

# menu_point = "latte"
# print(menu_point)
# print(calculate_order_total(menu_point, 2))

# print(get_most_expensive_drink())

# print(generate_wifi_password(14))

# s1 = [1, "tea"]
# s2 = [1]
# print(format_receipt(s1, s2))

