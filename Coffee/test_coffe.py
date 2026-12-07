"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import re
import unittest
from unittest.mock import patch

from coffee import (
    MENU,
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
    get_price,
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

    def test_invalid_type_name(self):
        with self.assertRaises(ValueError):
            get_price(5)


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_valid_order(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_zero_quantity_or_price(self):
        self.assertEqual(calculate_order_total(0, 150), 0)
        self.assertEqual(calculate_order_total(2, 0), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_invalid_types(self):
        with self.assertRaises(ValueError):
            calculate_order_total("latte", 5)
        with self.assertRaises(ValueError):
            calculate_order_total(2, "200")
        with self.assertRaises(ValueError):
            calculate_order_total(True, 150)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_empty_menu(self):
        with patch.dict(MENU, {}, clear=True):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length_and_composition(self):
        pwd = generate_wifi_password()
        self.assertEqual(len(pwd), 8)
        self.assertTrue(pwd.isalnum())
        self.assertTrue(any(c.isupper() for c in pwd))
        self.assertTrue(any(c.islower() for c in pwd))
        self.assertTrue(any(c.isdigit() for c in pwd))
        self.assertFalse(" " in pwd)

    def test_custom_length(self):
        pwd = generate_wifi_password(12)
        self.assertEqual(len(pwd), 12)

    def test_too_short_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_invalid_length_type(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("8")
        with self.assertRaises(ValueError):
            generate_wifi_password(8.5)


class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt(self):
        receipt = format_receipt("latte", 2)
        self.assertIsInstance(receipt, str)
        self.assertRegex(
            receipt,
            r"Чек CampusCoffee\nНапиток: latte\nКоличество: 2\nИтого: 560 руб\.",
        )

    def test_unknown_or_empty_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)
        with self.assertRaises(ValueError):
            format_receipt("raf", 1)

    def test_zero_or_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", 0)
        with self.assertRaises(ValueError):
            format_receipt("espresso", -3)

    def test_invalid_quantity_type(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", 1.5)
        with self.assertRaises(ValueError):
            format_receipt("espresso", "2")
        with self.assertRaises(ValueError):
            format_receipt("espresso", True)


if __name__ == "__main__":
    unittest.main()

