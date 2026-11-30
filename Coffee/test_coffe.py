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

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_numeric_name(self):
       with self.assertRaises(ValueError):
           get_price(5)

class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_two_lattes(self):
        self.assertEqual(calculate_order_total(2, 280), 560)

    def test_text_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 280)

class FormatReceiptTestCase(unittest.TestCase):
    def test_latte_receipt(self):
        self.assertEqual(
            format_receipt("latte", 2).strip().splitlines(),
            [
                "Чек CampusCoffee",
                "Напиток: latte",
                "Количество: 2",
                "Итого: 560 руб.",
            ],
        )
    
    def test_fractional_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", 1.5)

class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_fractional_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(7.5)


if __name__ == "__main__":
    unittest.main()
