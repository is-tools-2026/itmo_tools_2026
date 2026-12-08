"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import re
import unittest
from coffee import (
    MENU,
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


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_valid_order(self):
        self.assertEqual(calculate_order_total(3, 200), 600)
        self.assertAlmostEqual(calculate_order_total(2, 150.5), 301.0, places=2)

    def test_negative_values(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_wrong_types(self):
        with self.assertRaises((TypeError, ValueError)):
            calculate_order_total("latte", 5)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_empty_menu(self):
        original_menu = MENU.copy()
        MENU.clear()
        try:
            with self.assertRaises(ValueError):
                get_most_expensive_drink()
        finally:
            MENU.update(original_menu)


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_password_requirements(self):
        pwd = generate_wifi_password()
        self.assertEqual(len(pwd), 8)
        self.assertTrue(pwd.isalnum())
        self.assertTrue(any(c.islower() for c in pwd))
        self.assertTrue(any(c.isupper() for c in pwd))
        self.assertTrue(any(c.isdigit() for c in pwd))
        self.assertFalse(any(c in "!@#$%^&* " for c in pwd))

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(5)
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password("8")


class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt(self):
        receipt = format_receipt("latte", 2)
        self.assertTrue(bool(re.search(r"Чек CampusCoffee", receipt)))
        self.assertTrue(bool(re.search(r"Напиток:\s*latte", receipt)))
        self.assertTrue(bool(re.search(r"Количество:\s*2", receipt)))
        self.assertTrue(bool(re.search(r"Итого:\s*560\s*руб\.", receipt)))

    def test_invalid_receipt_inputs(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)
        with self.assertRaises(ValueError):
            format_receipt("latte", -3)


if __name__ == "__main__":
    unittest.main()