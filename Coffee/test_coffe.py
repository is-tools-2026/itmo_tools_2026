"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import string
import unittest
from unittest.mock import patch

from Coffee.coffe import (
    MENU,
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
    get_price,
)


class GetPriceTestCase(unittest.TestCase):
    def test_valid_drinks(self):
        self.assertEqual(get_price("espresso"), 150)
        self.assertEqual(get_price("capuccino"), 250)
        self.assertEqual(get_price("latte"), 280)
        self.assertEqual(get_price("americano"), 200)
        self.assertEqual(get_price("tea"), 120)
        self.assertEqual(get_price("hot_chocolate"), 220)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("raf")

    def test_empty_and_whitespace_name(self):
        with self.assertRaises(ValueError):
            get_price("")
        with self.assertRaises(ValueError):
            get_price("   ")

    def test_invalid_type(self):
        with self.assertRaises((ValueError, TypeError)):
            get_price(123)
        with self.assertRaises((ValueError, TypeError)):
            get_price(None)


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_positive_integers(self):
        self.assertEqual(calculate_order_total(3, 150), 450)
        self.assertEqual(calculate_order_total(1, 280), 280)

    def test_float_precision(self):
        # Проверка вычисления с дробным значением (assertAlmostEqual из методички)
        self.assertAlmostEqual(calculate_order_total(3, 99.99), 299.97, places=2)

    def test_zero_quantity_or_price(self):
        self.assertEqual(calculate_order_total(0, 150), 0)
        with self.assertRaises(ValueError):
            calculate_order_total(2, 0)

    def test_negative_values(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_invalid_types(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)
        with self.assertRaises(TypeError):
            calculate_order_total(2, "150")
        with self.assertRaises(TypeError):
            calculate_order_total(True, 150)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_default_menu_most_expensive(self):
        drink, price = get_most_expensive_drink()
        self.assertEqual(drink, "latte")
        self.assertEqual(price, 280)
        self.assertTrue(drink in MENU)

    def test_custom_menu(self):
        with patch.dict("coffee.MENU", {"espresso": 150, "matcha": 350}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("matcha", 350))

    def test_empty_menu(self):
        with patch.dict("coffee.MENU", {}, clear=True):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length_and_composition(self):
        allowed_chars = set(string.ascii_letters + string.digits)
        for _ in range(20):
            password = generate_wifi_password()
            self.assertEqual(len(password), 8)
            self.assertTrue(any(c.islower() for c in password))
            self.assertTrue(any(c.isupper() for c in password))
            self.assertTrue(any(c.isdigit() for c in password))
            self.assertTrue(set(password).issubset(allowed_chars))
            self.assertFalse(" " in password)

    def test_custom_valid_length(self):
        password = generate_wifi_password(12)
        self.assertEqual(len(password), 12)
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))

    def test_too_short_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_invalid_length_type(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(8.5)
        with self.assertRaises(TypeError):
            generate_wifi_password("8")
        with self.assertRaises(TypeError):
            generate_wifi_password(True)


class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt_content_and_format(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Чек CampusCoffee", receipt)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertIn("Итого: 560 руб.", receipt)
        self.assertFalse("---Чек Coffee---" in receipt)

    def test_empty_or_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_zero_and_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)
        with self.assertRaises(ValueError):
            format_receipt("latte", -3)

    def test_invalid_argument_types(self):
        with self.assertRaises(TypeError):
            format_receipt(123, 1)
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")
        with self.assertRaises(TypeError):
            format_receipt("latte", True)


if __name__ == "__main__":
    unittest.main()