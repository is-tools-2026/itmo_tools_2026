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

def get_price(drink_name):
    if not isinstance(drink_name, str) or drink_name not in MENU:
        raise ValueError(f"Напиток '{drink_name}' не найден в меню")
    return MENU[drink_name]

def calculate_order_total(quantity, price):
    if not isinstance(quantity, int) or isinstance(quantity, bool):
        raise TypeError("Количество должно быть целым числом")
    if not isinstance(price, (int, float)) or isinstance(price, bool):
        raise TypeError("Цена должна быть числом")
    if quantity <= 0:
        raise ValueError("Количество напитков должно быть больше нуля")
    if price < 0:
        raise ValueError("Цена не может быть отрицательной")
    return quantity * price

def get_most_expensive_drink():
    if not MENU:
        raise ValueError("Меню пустое")
    name = max(MENU, key=MENU.get)
    return name, MENU[name]

def generate_wifi_password(length=8):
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

def format_receipt(drink_name, quantity):
    if not drink_name or not isinstance(drink_name, str):
        raise ValueError("Название напитка не может быть пустым")
    if drink_name not in MENU:
        raise ValueError("Напитка нет в меню")
    if not isinstance(quantity, int) or isinstance(quantity, bool) or quantity <= 0:
        raise ValueError("Количество должно быть положительным целым числом")

    total = calculate_order_total(quantity, get_price(drink_name))

    return (
        f"\n---Чек CampusCoffee---\n"
        f"Напиток: {drink_name}\n"
        f"Количество: {quantity}\n"
        f"Итого: {total} руб.\n"
    )