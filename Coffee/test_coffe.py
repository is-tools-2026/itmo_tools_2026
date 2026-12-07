"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest
import string
from unittest.mock import patch

from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt
)   

# Пример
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

    def test_number_instead_of_name(self):
       with self.assertRaises(ValueError):
           get_price(5)

class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_normal_order(self):
        self.assertEqual(calculate_order_total(2, 150), 300)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 150), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

class MostExpensiveDrinkTestCase(unittest.TestCase):
    def test_current_menu(self):
        self.assertEqual(
            get_most_expensive_drink(),
            ("latte", 280)
        )

    def test_one_drink(self):
        with patch("coffee.MENU", {"tea": 120}):
            self.assertEqual(
                get_most_expensive_drink(),
                ("tea", 120)
            )

    def test_changed_menu(self):
        with patch("coffee.MENU", {"tea": 120, "espresso": 300}):
            self.assertEqual(
                get_most_expensive_drink(),
                ("espresso", 300)
            )

    def test_empty_menu(self):
        with patch("coffee.MENU", {}):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()

class WifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_allowed_characters(self):
        password = generate_wifi_password()
        allowed = string.ascii_letters + string.digits
        self.assertFalse(any(char not in allowed for char in password))

    def test_has_uppercase(self):
        password = generate_wifi_password()
        self.assertTrue(any(char in string.ascii_uppercase for char in password))

    def test_has_lowercase(self):
        password = generate_wifi_password()
        self.assertTrue(any(char in string.ascii_lowercase for char in password))

    def test_has_digit(self):
        password = generate_wifi_password()
        self.assertTrue(any(char in string.digits for char in password))

    def test_short_length(self):
        for length in (7, 0, -1):
            with self.subTest(length=length):
                with self.assertRaises(ValueError):
                    generate_wifi_password(length)

    def test_wrong_type(self):
        for length in ("8", 8.5, None):
            with self.subTest(length=length):
                with self.assertRaises(TypeError):
                    generate_wifi_password(length)

class FormatReceiptTestCase(unittest.TestCase):
    def test_receipt_format(self):
        expected = (
            "Чек CampusCoffee\n"
            "Напиток: latte\n"
            "Количество: 2\n"
            "Итого: 560 руб."
        )
        self.assertEqual(format_receipt("latte", 2).strip(), expected)

    def test_total(self):
        receipt = format_receipt("latte", 2)
        total_text = receipt.split("Итого: ")[1].split(" руб.")[0]
        self.assertAlmostEqual(float(total_text), 560.0)

    def test_zero_quantity(self):
        receipt = format_receipt("latte", 0)
        self.assertIn("Итого: 0 руб.", receipt)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")

    def test_fractional_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", 1.5)



if __name__ == "__main__":
    unittest.main()