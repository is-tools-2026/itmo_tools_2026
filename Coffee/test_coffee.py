"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest
import re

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

    def test_wrong_type(self):
       with self.assertRaises(TypeError):
           get_price(5)

class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 280)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(3, -280)

    def test_wrong_type_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("3", 280)

    def test_wrong_type_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, None)

    def test_float_total(self):
        self.assertAlmostEqual(calculate_order_total(2, 10.5), 21.0)

class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_returns_latte(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")

    def test_price_is_280(self):
        _, price = get_most_expensive_drink()
        self.assertEqual(price, 280)

    def test_is_tuple_of_two(self):
        result = get_most_expensive_drink()
        self.assertTrue(isinstance(result, tuple))
        self.assertEqual(len(result), 2)

class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_length_8(self):
        self.assertEqual(len(generate_wifi_password(8)), 8)

    def test_length_12(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_has_lowercase(self):
        pwd = generate_wifi_password(8)
        self.assertTrue(any(c.islower() for c in pwd))

    def test_has_uppercase(self):
        pwd = generate_wifi_password(8)
        self.assertTrue(any(c.isupper() for c in pwd))

    def test_has_digit(self):
        pwd = generate_wifi_password(8)
        self.assertTrue(any(c.isdigit() for c in pwd))

    def test_only_latin_and_digits(self):
        pwd = generate_wifi_password(8)
        self.assertTrue(re.fullmatch(r"[A-Za-z0-9]+", pwd))

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_wrong_type(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(None)
    
    def test_password_is_not_empty(self):
        pwd = generate_wifi_password(8)
        self.assertFalse(pwd == "")

class FormatReceiptTestCase(unittest.TestCase):
    def test_contains_drink(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("latte", receipt)

    def test_contains_quantity(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("2", receipt)

    def test_total_correct(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("560", receipt)

    def test_receipt_format(self):
        receipt = format_receipt("latte", 1)
        self.assertIn("Чек", receipt)
        self.assertIn("Итого", receipt)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 2)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 2)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        receipt = format_receipt("latte", 0)
        self.assertIn("0", receipt)

    def test_wrong_type_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", None)


if __name__ == "__main__":
    unittest.main()