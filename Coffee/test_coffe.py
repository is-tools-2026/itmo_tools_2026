"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest
import string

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

    def test_empty_name(self):
       with self.assertRaises(ValueError):
           get_price(5)
#тесты функции calculate_order_total(quantity, price)

class CalculateOrderTotalTest(unittest.TestCase):

    def test_normal_order(self):
        self.assertEqual(calculate_order_total(5, 280), 1400)

    def test_single_drink(self):
        self.assertEqual(calculate_order_total(1, 150), 150)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 200), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(5, 0), 0)

    def test_fractional_price(self):
        self.assertAlmostEqual(calculate_order_total(3, 0.1), 0.3)

#тесты функции get_most_expensive_drink():

class GetMostExpensiveDrinkTest(unittest.TestCase):

    def test_most_expensive_drink_name(self):
        result = get_most_expensive_drink()
        self.assertEqual(result[0], "latte")

    def test_most_expensive_drink_price(self):
        result = get_most_expensive_drink()
        self.assertEqual(result[1], 280)

    def test_result_is_tuple(self):
        result = get_most_expensive_drink()
        self.assertTrue(isinstance(result, tuple))

#тесты функции generate_wifi_password(length=8):

class GenerateWifiPasswordTest(unittest.TestCase):

    def test_default_password_length(self):
        password = generate_wifi_password()
        self.assertEqual(len(password), 8)

    def test_custom_password_length(self):
        password = generate_wifi_password(12)
        self.assertEqual(len(password), 12)

    def test_password_has_uppercase(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.isupper() for c in password))

    def test_password_has_lowercase(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.islower() for c in password))

    def test_password_has_digit(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.isdigit() for c in password))

    def test_password_contains_only_letters_and_digits(self):
        password = generate_wifi_password()
        allowed_chars = string.ascii_letters + string.digits

        self.assertFalse(any(c not in allowed_chars for c in password))

    def test_short_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

#тесты функции format_receipt(drink_name, quantity):

class FormatReceiptTest(unittest.TestCase):

    def test_receipt_contains_drink_name(self):
        receipt = format_receipt("latte", 1)
        self.assertTrue("Напиток: latte" in receipt)

    def test_receipt_contains_quantity(self):
        receipt = format_receipt("latte", 2)
        self.assertTrue("Количество: 2" in receipt)

    def test_receipt_contains_total(self):
        receipt = format_receipt("latte", 2)
        self.assertTrue("Итого: 560 руб." in receipt)

    def test_receipt_contains_title(self):
        receipt = format_receipt("espresso", 1)
        self.assertTrue("Чек Coffee" in receipt)

    def test_empty_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        receipt = format_receipt("latte", 0)
        self.assertTrue("Итого: 0 руб." in receipt)

if __name__ == "__main__":
    unittest.main()