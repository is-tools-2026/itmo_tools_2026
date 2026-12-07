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

    def test_empty_name(self):
       with self.assertRaises(ValueError):
           get_price(5)

class CalculateOrderTotalTestCase(unittest.TestCase):

    def test_for_three_drinks(self):
        self.assertEqual(calculate_order_total(3,150),450)
    
    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0,150), 0)
    
    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(3, -150)

    def test_quantity_as_string(self):
        with self.assertRaises(TypeError):
            calculate_order_total("3", 150)

    def test_fractional_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, 150.5)

    def test_boolean_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 150)

    def test_boolean_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, True)


if __name__ == "__main__":
    unittest.main()