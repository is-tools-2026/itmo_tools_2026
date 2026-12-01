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
    def test_simple(self):
        self.assertEqual(calculate_order_total('latte',3), 840)
    def test_neg(self):
        with self.assertRaises(ValueError):
            calculate_order_total('latte',-1)
    def test_zero(self):
        with self.assertRaises(ValueError):
            calculate_order_total('latte',0)
    def test_string(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", "b")
class ExpensiveDrinkTestCase(unittest.TestCase):
    def test_simple(self):
        most_expensive = get_most_expensive_drink()
        drink = most_expensive[0]
        price = most_expensive[1]
        self.assertEqual(drink, "latte")
        self.assertEqual(price, 280)
    def test_type(self):
        most_expensive = get_most_expensive_drink()
        drink = most_expensive[0]
        price = most_expensive[1]
        self.assertIsInstance(drink, str)
        self.assertIsInstance(price, (int, float))
    def test_neg(self):
        most_expensive = get_most_expensive_drink()
        drink = most_expensive[0]
        price = most_expensive[1]
        self.assertGreater(price, 0)
class WifiPasswordTestCase(unittest.TestCase):
    def test_len_simple(self):
        code = generate_wifi_password()
        self.assertEqual(len(code),8)
        self.assertIsInstance(code, str)
    def test_with_args(self):
        with self.assertRaises((ValueError, TypeError)):
            generate_wifi_password(1)
class ReceiptTestCase(unittest.TestCase):
    def test_receipt_simple(self):
        receipt = format_receipt("latte", 2)
        self.assertIsInstance(receipt, str)
        self.assertIn("latte", receipt)

    def test_receipt_drink_type(self):
        with self.assertRaises((ValueError, TypeError)):
            format_receipt(2, 2)

    def test_format_receipt_quantity_type(self):
        with self.assertRaises((ValueError, TypeError)):
            format_receipt("latte", "two")


if __name__ == "__main__":
    unittest.main()