"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest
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

    def test_invalid_type(self):
       with self.assertRaises(ValueError):
           get_price(5)

    def test_hash_type(self):
        with self.assertRaises((TypeError, ValueError)):
            get_price(["latte"])

class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_calculate_order_total(self):
        self.assertEqual(calculate_order_total(3, 150), 450)


    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 150), 0)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_invalid_type(self):
        with self.assertRaises((TypeError, ValueError)):
            calculate_order_total("latte", 5)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_float_price(self):
        self.assertAlmostEqual(calculate_order_total(3, 0.1), 0.3)

    def test_invalid_price_type(self):
        with self.assertRaises((TypeError, ValueError)):
            calculate_order_total(2, "150")


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_return_type_and_positive_price(self):
        result = get_most_expensive_drink()
        self.assertTrue(isinstance(result, tuple))
        self.assertEqual(len(result), 2)
        self.assertTrue(result[1] > 0)

    def test_empty_menu(self):
        with patch.dict("coffee.MENU", {}, clear=True):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        pwd = generate_wifi_password()
        self.assertEqual(len(pwd), 8)

    def test_custom_length(self):
        pwd = generate_wifi_password(12)
        self.assertEqual(len(pwd), 12)

    def test_password_requirements(self):
        pwd = generate_wifi_password(10)
        self.assertTrue(any(c.isupper() for c in pwd))
        self.assertTrue(any(c.islower() for c in pwd))
        self.assertTrue(any(c.isdigit() for c in pwd))
        self.assertTrue(pwd.isalnum() and pwd.isascii())
        self.assertFalse(" " in pwd)

    def test_too_short_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_and_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_invalid_length_type(self):
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password("8")
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password(8.5)


class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Чек CampusCoffee", receipt)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertIn("Итого: 560 руб.", receipt)

    def test_empty_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 2)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("cola", 2)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)

    def test_invalid_quantity_type(self):
        with self.assertRaises((TypeError, ValueError)):
            format_receipt("latte", "2")

    def test_invalid_drink_type(self):
        with self.assertRaises((TypeError, ValueError)):
            format_receipt(["latte"], 2)


if __name__ == "__main__":
    unittest.main()