"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import re
import unittest
from unittest.mock import patch

import coffee
from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt,
)


class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_non_string_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_unhashable_name(self):
        with self.assertRaises(ValueError):
            get_price(["latte"])


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_normal_order(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 200), 0)

    def test_float_price(self):
        self.assertAlmostEqual(calculate_order_total(3, 99.99), 299.97, places=2)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_string_argument(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_bool_argument(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 150)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_return_type(self):
        result = get_most_expensive_drink()
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)

    def test_empty_menu(self):
        with patch.dict(coffee.MENU, {}, clear=True):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        pwd = generate_wifi_password()
        self.assertEqual(len(pwd), 8)

    def test_custom_length(self):
        pwd = generate_wifi_password(16)
        self.assertEqual(len(pwd), 16)

    def test_password_complexity(self):
        pwd = generate_wifi_password(12)
        self.assertTrue(any(c.islower() for c in pwd))
        self.assertTrue(any(c.isupper() for c in pwd))
        self.assertTrue(any(c.isdigit() for c in pwd))
        self.assertTrue(pwd.isalnum())
        self.assertFalse(any(c.isspace() for c in pwd))

    def test_too_short_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_and_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_invalid_length_type(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("8")
        with self.assertRaises(TypeError):
            generate_wifi_password(8.5)
        with self.assertRaises(TypeError):
            generate_wifi_password(True)


class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt_format(self):
        receipt = format_receipt("latte", 2)
        pattern = (
            r"^Чек CampusCoffee\n"
            r"Напиток: latte\n"
            r"Количество: 2\n"
            r"Итого: 560 руб\.$"
        )
        self.assertRegex(receipt, pattern)

    def test_empty_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("mocha", 1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", -3)

    def test_invalid_types(self):
        with self.assertRaises(ValueError):
            format_receipt(123, 1)
        with self.assertRaises(TypeError):
            format_receipt("espresso", "2")
        with self.assertRaises(TypeError):
            format_receipt("espresso", 1.5)


if __name__ == "__main__":
    unittest.main()