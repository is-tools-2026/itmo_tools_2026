import random
import string

# Меню кофейни: название -> цена
MENU = {
    "espresso": 150,
    "capuccino": 250,
    "latte": 280,
    "americano": 200,
    "tea": 120,
    "hot_chocolate": 220,
}

# Скидки: код -> процент
DISCOUNTS = {
    "STUDENT10": 10,
    "TEACHER15": 15,
    "HAPPY_HOUR": 20,
    "FIRST_ORDER": 5,
}

def get_price(drink_name):
    """Возвращает цену напитка по его названию."""
    if not isinstance(drink_name, str):
        raise TypeError("Название напитка должно быть строкой")
    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]

def calculate_order_total(quantity, price):
    """Вычисляет стоимость заказа с проверкой типов."""
    if not isinstance(quantity, (int, float)) or not isinstance(price, (int, float)):
        raise TypeError("Количество и цена должны быть числами")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    return quantity * price

def get_most_expensive_drink():
    """Возвращает самый дорогой напиток в меню."""
    if not MENU:
        raise ValueError("Меню пустое!")
    name = max(MENU, key=MENU.get)
    return name, MENU[name]

def generate_wifi_password(length=8):
    """Генерирует пароль для Wi-Fi кофейни с проверкой условий."""
    if not isinstance(length, int):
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

def format_receipt(drink_name, quantity):
    """Формирует текст чека с проверкой данных."""
    if not isinstance(drink_name, str):
        raise TypeError("Название напитка должно быть строкой")
    if not drink_name:
        raise ValueError("Название напитка не может быть пустым")
    if drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    
    if not isinstance(quantity, (int, float)):
        raise TypeError("Количество должно быть числом")
    if quantity < 0:
        raise ValueError("Количество не может быть отрицательным")

    price = MENU[drink_name]
    total = price * quantity
    
    return (
        f"\nЧек CampusCoffee\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб.\n"
    )