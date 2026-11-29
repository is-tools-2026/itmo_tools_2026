"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».

Запуск (из папки Coffee):
    python -m unittest test_coffe.py -v
"""

import os
import re
import string
import subprocess
import sys
import unittest
from unittest.mock import patch

import coffee
from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt
)


# ============================================================
# Модуль целиком
# ============================================================

class ModuleImportTestCase(unittest.TestCase):
    def test_import_prints_nothing(self):
        """Импорт модуля не должен ничего печатать (нет побочных эффектов)."""
        # отдельный процесс: импорт не влияет на остальные тесты
        folder = os.path.dirname(os.path.abspath(__file__))
        result = subprocess.run(
            [sys.executable, "-c", "import coffee"],
            cwd=folder, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, 0)
        self.assertEqual(result.stdout, "")


# ============================================================
# get_price — цена напитка
# ============================================================

class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_all_menu_prices(self):
        for drink, price in coffee.MENU.items():
            with self.subTest(drink=drink):
                self.assertEqual(get_price(drink), price)

    def test_price_is_int(self):
        self.assertIsInstance(get_price("latte"), int)

    def test_unknown_drink(self):
        with self.assertRaisesRegex(ValueError, "не найден"):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_name_is_case_sensitive(self):
        with self.assertRaises(ValueError):
            get_price("Latte")

    def test_unicode_name(self):
        with self.assertRaises(ValueError):
            get_price("латте")

    def test_number_name(self):
        with self.assertRaisesRegex(TypeError, "строкой"):
            get_price(5)

    def test_none_name(self):
        with self.assertRaisesRegex(TypeError, "строкой"):
            get_price(None)

    def test_list_name(self):
        with self.assertRaisesRegex(TypeError, "строкой"):
            get_price(["latte"])


# ============================================================
# calculate_order_total — стоимость заказа
# ============================================================

class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_basic_total(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_single_item(self):
        self.assertEqual(calculate_order_total(1, 150), 150)

    def test_result_is_int(self):
        self.assertIsInstance(calculate_order_total(2, 120), int)

    def test_float_price(self):
        self.assertAlmostEqual(calculate_order_total(3, 99.9), 299.7)

    def test_big_quantity(self):
        self.assertEqual(calculate_order_total(10000, 200), 2000000)

    def test_zero_quantity(self):
        with self.assertRaisesRegex(ValueError, "больше нуля"):
            calculate_order_total(0, 280)

    def test_negative_quantity(self):
        with self.assertRaisesRegex(ValueError, "больше нуля"):
            calculate_order_total(-2, 280)

    def test_zero_price(self):
        with self.assertRaisesRegex(ValueError, "больше нуля"):
            calculate_order_total(2, 0)

    def test_negative_price(self):
        with self.assertRaisesRegex(ValueError, "больше нуля"):
            calculate_order_total(2, -150)

    def test_string_quantity(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            calculate_order_total("latte", 5)

    def test_float_quantity(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            calculate_order_total(1.5, 280)

    def test_bool_quantity(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            calculate_order_total(True, 280)

    def test_string_price(self):
        with self.assertRaisesRegex(TypeError, "числом"):
            calculate_order_total(2, "280")

    def test_none_price(self):
        with self.assertRaisesRegex(TypeError, "числом"):
            calculate_order_total(2, None)


# ============================================================
# get_most_expensive_drink — самый дорогой напиток
# ============================================================

class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_returns_latte(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_returns_tuple(self):
        result = get_most_expensive_drink()
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)

    def test_price_is_max_of_menu(self):
        name, price = get_most_expensive_drink()
        self.assertTrue(name in coffee.MENU)
        self.assertEqual(price, max(coffee.MENU.values()))

    def test_not_cheapest(self):
        name, _ = get_most_expensive_drink()
        self.assertFalse(name == "tea")

    def test_new_expensive_drink(self):
        with patch.dict(coffee.MENU, {"raf": 350}):
            self.assertEqual(get_most_expensive_drink(), ("raf", 350))

    def test_single_drink_menu(self):
        with patch.dict(coffee.MENU, {"tea": 120}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("tea", 120))

    def test_empty_menu(self):
        with patch.dict(coffee.MENU, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "Меню пусто"):
                get_most_expensive_drink()


# ============================================================
# generate_wifi_password — пароль от Wi-Fi
# ============================================================

class GenerateWifiPasswordTestCase(unittest.TestCase):
    ALLOWED = set(string.ascii_letters + string.digits)

    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(16)), 16)

    def test_returns_string(self):
        self.assertIsInstance(generate_wifi_password(), str)

    def test_only_latin_letters_and_digits(self):
        for _ in range(100):
            password = generate_wifi_password()
            self.assertTrue(set(password) <= self.ALLOWED)

    def test_has_upper_lower_digit(self):
        for _ in range(100):
            password = generate_wifi_password()
            self.assertTrue(any(c.isupper() for c in password))
            self.assertTrue(any(c.islower() for c in password))
            self.assertTrue(any(c.isdigit() for c in password))

    def test_passwords_are_random(self):
        self.assertNotEqual(generate_wifi_password(), generate_wifi_password())

    def test_too_short(self):
        with self.assertRaisesRegex(ValueError, "не меньше 8"):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-8)

    def test_string_length(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            generate_wifi_password("8")

    def test_float_length(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            generate_wifi_password(8.5)

    def test_none_length(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            generate_wifi_password(None)

    def test_bool_length(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            generate_wifi_password(True)


# ============================================================
# format_receipt — чек
# ============================================================

class FormatReceiptTestCase(unittest.TestCase):
    RECEIPT_PATTERN = re.compile(
        r"Чек CampusCoffee\n"
        r"Напиток: [a-z_]+\n"
        r"Количество: \d+\n"
        r"Итого: \d+ руб\."
    )

    def test_exact_receipt(self):
        expected = (
            "Чек CampusCoffee\n"
            "Напиток: latte\n"
            "Количество: 2\n"
            "Итого: 560 руб."
        )
        self.assertEqual(format_receipt("latte", 2), expected)

    def test_receipt_format_regex(self):
        self.assertRegex(format_receipt("espresso", 3), self.RECEIPT_PATTERN)

    def test_receipt_contains_total(self):
        receipt = format_receipt("tea", 3)
        self.assertIn("Итого:", receipt)
        self.assertIn("360 руб.", receipt)

    def test_receipt_is_string(self):
        self.assertIsInstance(format_receipt("americano", 1), str)

    def test_big_quantity(self):
        self.assertIn("Итого: 150000 руб.", format_receipt("espresso", 1000))

    def test_empty_name(self):
        with self.assertRaisesRegex(ValueError, "пустым"):
            format_receipt("", 1)

    def test_unknown_drink(self):
        with self.assertRaisesRegex(ValueError, "нет в меню"):
            format_receipt("mojito", 1)

    def test_negative_quantity(self):
        with self.assertRaisesRegex(ValueError, "больше нуля"):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        with self.assertRaisesRegex(ValueError, "больше нуля"):
            format_receipt("latte", 0)

    def test_string_quantity(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            format_receipt("latte", "2")

    def test_float_quantity(self):
        with self.assertRaisesRegex(TypeError, "целым числом"):
            format_receipt("latte", 1.5)

    def test_none_name(self):
        with self.assertRaisesRegex(TypeError, "строкой"):
            format_receipt(None, 1)


if __name__ == "__main__":
    unittest.main()
