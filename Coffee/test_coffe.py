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

class CoffeeTestCase(unittest.TestCase):

    def test_get_price_valid(self):
        self.assertEqual(get_price("espresso"), 150)
        self.assertEqual(get_price("latte"), 280)

    def test_get_price_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_get_price_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_get_price_wrong_type(self):
        with self.assertRaises(Exception):
            get_price(5)

    def test_calculate_order_total_valid(self):
        self.assertEqual(calculate_order_total(2, 150), 300)
        self.assertEqual(calculate_order_total(0, 150), 0)

    def test_calculate_order_total_negative(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)
        with self.assertRaises(ValueError):
            calculate_order_total(1, -150)

    def test_calculate_order_total_string(self):
        with self.assertRaises(TypeError):
            calculate_order_total("2", 150)

    def test_get_most_expensive_drink(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)
        self.assertTrue(price > 0) 
        self.assertFalse(price < 100) 

    def test_generate_wifi_password_valid(self):
        password = generate_wifi_password(10)
        self.assertEqual(len(password), 10) 
        self.assertTrue(any(c.islower() for c in password)) 
        self.assertTrue(any(c.isupper() for c in password)) 
        self.assertTrue(any(c.isdigit() for c in password)) 

    def test_generate_wifi_password_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(5)

    def test_generate_wifi_password_wrong_type(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("8")

    def test_format_receipt_valid(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Чек Coffee", receipt)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertIn("Итого: 560 руб.", receipt)

    def test_format_receipt_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_format_receipt_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown", 1)

    def test_format_receipt_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_format_receipt_wrong_quantity_type(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")

if __name__ == "__main__":
    unittest.main()