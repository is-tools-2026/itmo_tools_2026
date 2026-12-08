"""Проверки функций кофейни для лабораторной работы № 4."""

import string
import unittest

from coffee import (
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
    get_price,
)


class GetPriceTestCase(unittest.TestCase):
    def test_known_drinks(self):
        self.assertEqual(get_price("espresso"), 150)
        self.assertEqual(get_price("latte"), 280)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_wrong_type(self):
        with self.assertRaises(ValueError):
            get_price(["latte"])


class OrderTotalTestCase(unittest.TestCase):
    def test_regular_order(self):
        self.assertEqual(calculate_order_total(2, 150), 300)

    def test_fractional_price(self):
        self.assertAlmostEqual(calculate_order_total(3, 0.1), 0.3)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(0, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_wrong_quantity_type(self):
        with self.assertRaises(ValueError):
            calculate_order_total("latte", 5)


class MostExpensiveTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        name, price = get_most_expensive_drink()
        self.assertEqual((name, price), ("latte", 280))
        self.assertTrue(price >= get_price("espresso"))


class WifiPasswordTestCase(unittest.TestCase):
    def test_password_rules(self):
        for length in (8, 12):
            with self.subTest(length=length):
                password = generate_wifi_password(length)
                self.assertEqual(len(password), length)
                self.assertTrue(any(c.islower() for c in password))
                self.assertTrue(any(c.isupper() for c in password))
                self.assertTrue(any(c.isdigit() for c in password))
                self.assertFalse(set(password) - set(string.ascii_letters + string.digits))

    def test_short_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_wrong_length_type(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("8")


class ReceiptTestCase(unittest.TestCase):
    def test_receipt_content(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Чек CampusCoffee", receipt)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertIn("Итого: 560 руб.", receipt)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_wrong_quantity_type(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", "2")


if __name__ == "__main__":
    unittest.main()
