"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import contextlib
import importlib
import io
import re
import string
import unittest
from unittest.mock import patch

import coffee
from coffee import (
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
    get_price,
)


# Пример
class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_all_menu_prices(self):
        expected = {
            "espresso": 150, "capuccino": 250, "latte": 280,
            "americano": 200, "tea": 120, "hot_chocolate": 220,
        }
        self.assertEqual({name: get_price(name) for name in expected}, expected)

    def test_price_return_type(self):
        self.assertIsInstance(get_price("latte"), int)

    def test_unknown_drink(self):
        with self.assertRaisesRegex(ValueError, "не найден"):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_numeric_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_none_name(self):
        with self.assertRaises(ValueError):
            get_price(None)

    def test_list_name(self):
        with self.assertRaises(ValueError):
            get_price(["latte"])

    def test_unicode_name(self):
        with self.assertRaises(ValueError):
            get_price("латте")


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_regular_order(self):
        self.assertEqual(calculate_order_total(3, 150), 450)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_fractional_price(self):
        self.assertAlmostEqual(calculate_order_total(3, 19.99), 59.97)

    def test_large_integer_order(self):
        self.assertEqual(calculate_order_total(10**6, 280), 280000000)

    def test_negative_quantity(self):
        with self.assertRaisesRegex(ValueError, "Количество"):
            calculate_order_total(-1, 280)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -280)

    def test_fractional_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(1.5, 280)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_boolean_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 280)

    def test_string_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(2, "280")

    def test_none_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(2, None)

    def test_boolean_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(2, True)

    def test_nan_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, float("nan"))

    def test_infinite_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, float("inf"))

    def test_overflowing_total(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, 1e308)

    def test_overflowing_integer_to_float(self):
        with self.assertRaises(ValueError):
            calculate_order_total(10**400, 1.5)


class MostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_single_drink_menu(self):
        with patch.dict(coffee.MENU, {"tea": 120}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("tea", 120))

    def test_equal_prices_keep_first_drink(self):
        with patch.dict(coffee.MENU, {"first": 300, "second": 300}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("first", 300))

    def test_empty_menu(self):
        with patch.dict(coffee.MENU, {}, clear=True):
            with self.assertRaisesRegex(ValueError, "Меню пусто"):
                get_most_expensive_drink()

    def test_menu_is_not_changed(self):
        original = coffee.MENU.copy()
        get_most_expensive_drink()
        self.assertEqual(coffee.MENU, original)


class WifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(20)), 20)

    def test_character_classes(self):
        password = generate_wifi_password()
        self.assertTrue(any(char.islower() for char in password))
        self.assertTrue(any(char.isupper() for char in password))
        self.assertTrue(any(char.isdigit() for char in password))

    def test_only_ascii_letters_and_digits(self):
        password = generate_wifi_password(32)
        self.assertFalse(set(password) - set(string.ascii_letters + string.digits))

    def test_too_short_password(self):
        with self.assertRaisesRegex(ValueError, "не меньше 8"):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-1)

    def test_fractional_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(8.5)

    def test_string_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("8")

    def test_boolean_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(True)

    def test_none_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(None)


class FormatReceiptTestCase(unittest.TestCase):
    def test_exact_receipt(self):
        expected = (
            "\n---Чек Coffee---\n"
            "Напиток: latte\n"
            "Количество: 2\n"
            "Итого: 560 руб.\n"
        )
        self.assertEqual(format_receipt("latte", 2), expected)

    def test_receipt_fields(self):
        receipt = format_receipt("tea", 3)
        self.assertIn("Напиток:", receipt)
        self.assertIn("Итого:", receipt)
        self.assertIsNotNone(re.fullmatch(
            r"\n---Чек Coffee---\nНапиток: tea\nКоличество: 3\nИтого: 360 руб\.\n",
            receipt,
        ))

    def test_zero_quantity(self):
        self.assertIn("Итого: 0 руб.", format_receipt("latte", 0))

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_fractional_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", 1.5)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")

    def test_boolean_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", True)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_invalid_name_type(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte"], 1)


class ModuleImportTestCase(unittest.TestCase):
    def test_import_has_no_output(self):
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            importlib.reload(coffee)
        self.assertEqual(output.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
