"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest

from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt,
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

    def test_non_string_name(self):
        with self.assertRaises(ValueError):
            get_price(5)


class CoffeeTests(unittest.TestCase):
    def test_total(self):
        self.assertEqual(calculate_order_total(3, 150), 450)

    def test_most_expensive(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_password(self):
        password = generate_wifi_password(12)
        self.assertEqual(len(password), 12)
        for pattern in ("[a-z]", "[A-Z]", "[0-9]"):
            self.assertRegex(password, pattern)

    def test_receipt(self):
        self.assertIn("Итого: 560 руб.", format_receipt("latte", 2))

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("tea", -1)
