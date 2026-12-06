"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest
import re


from coffee import (
    MENU,
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt
)   

# ============================================================
# ТЕСТЫ ФУНКЦИИ get_price()
# ============================================================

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

# ============================================================
# ТЕСТЫ ФУНКЦИИ calculate_order_total()
# ============================================================

class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_valid_order(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_float_price_almost_equal(self):
        self.assertAlmostEqual(calculate_order_total(3, 199.99), 599.97, places=2)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(0, 200)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_invalid_string_argument(self):
        with self.assertRaises((TypeError, ValueError)):
            calculate_order_total("latte", 5)

    def test_boolean_argument(self):
        with self.assertRaises((TypeError, ValueError)):
            calculate_order_total(True, 150)


# ============================================================
# ТЕСТЫ ФУНКЦИИ get_most_expensive_drink()
# ============================================================

class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        result = get_most_expensive_drink()
        self.assertIsInstance(result, tuple)
        self.assertEqual(result, ("latte", 280))

    def test_empty_menu(self):
        saved_menu = MENU.copy()
        try:
            MENU.clear()          
            with self.assertRaises(ValueError):
                get_most_expensive_drink()
        finally:
            MENU.update(saved_menu) 

# ============================================================
# ТЕСТЫ ФУНКЦИИ generate_wifi_password()
# ============================================================

class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        pwd = generate_wifi_password()
        self.assertEqual(len(pwd), 8)

    def test_password_complexity_and_charset(self):
        pwd = generate_wifi_password()
        self.assertTrue(pwd.isalnum() and pwd.isascii())
        self.assertFalse(" " in pwd)
        self.assertTrue(any(c.isupper() for c in pwd))
        self.assertTrue(any(c.islower() for c in pwd))
        self.assertTrue(any(c.isdigit() for c in pwd))

    def test_short_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_long_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(11)

    def test_zero_and_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_invalid_length_type(self):
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password("8")

# ============================================================
# ТЕСТЫ ФУНКЦИИ format_receipt()
# ============================================================

class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt_regex(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("latte", receipt)
        self.assertRegex(
            receipt,
            r"Чек CampusCoffee\s+Напиток: latte\s+Количество: 2\s+Итого: 560 руб\.")

    def test_empty_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("raf coffee", 1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", -1)

    def test_invalid_quantity_type(self):
        with self.assertRaises((TypeError, ValueError)):
            format_receipt("espresso", "2")


if __name__ == "__main__":
    unittest.main()