"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest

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

    def test_empty_name_first(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_non_string_name(self):
       with self.assertRaises(ValueError):
           get_price(5)
class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_total_for_multiple_drinks(self):
        result = calculate_order_total(3, 200)
        self.assertEqual(result, 600)

    def test_total_almost_equal(self):
        self.assertAlmostEqual(calculate_order_total(3, 200), 600.0)

    def test_text_quantity_raises_type_error(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_negative_quantity_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 200)

    def test_negative_price_raises_value_error(self):
        with self.assertRaises(ValueError):
            calculate_order_total(1, -200)
    def test_text_price_raises_type_error(self):
        with self.assertRaises(TypeError):
            calculate_order_total(1, "200")

class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_returns_most_expensive_drink(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_password_has_required_characters(self):
        password = generate_wifi_password(8)

        self.assertEqual(len(password), 8)
        self.assertTrue(any(char.islower() for char in password))
        self.assertTrue(any(char.isupper() for char in password))
        self.assertTrue(any(char.isdigit() for char in password))
        self.assertFalse(any(not char.isalnum() for char in password))
        self.assertTrue(password.isascii())

    def test_password_too_short_raises_value_error(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

class FormatReceiptTestCase(unittest.TestCase):
    def test_format_receipt_for_latte(self):
        receipt = format_receipt("latte", 2)

        self.assertEqual(
            receipt,
            "\n---Чек Coffee---\n"
            "Напиток: latte\n"
            "Количество: 2\n"
            "Итого: 560 руб.\n"
        )

    def test_empty_drink_name_raises_value_error(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink_raises_value_error(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_negative_quantity_raises_value_error(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

if __name__ == "__main__":
    unittest.main()
