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


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_valid_order_total(self):
        self.assertEqual(calculate_order_total(3, 150), 450)

    def test_float_price_almost_equal(self):
        self.assertAlmostEqual(calculate_order_total(3, 199.99), 599.97, places=2)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(0, 150)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_zero_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, 0)

    def test_invalid_string_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_bool_quantity_rejected(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 150)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_returns_most_expensive_drink(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_does_not_return_cheapest_drink(self):
        result = get_most_expensive_drink()
        self.assertFalse(result == ("tea", 120))


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_password_length(self):
        password = generate_wifi_password()
        self.assertEqual(len(password), 8)

    def test_custom_password_length(self):
        password = generate_wifi_password(12)
        self.assertEqual(len(password), 12)

    def test_password_requirements(self):
        password = generate_wifi_password(10)
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertTrue(password.isalnum())

    def test_password_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_and_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_invalid_length_type(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(True)
        with self.assertRaises(TypeError):
            generate_wifi_password(8.5)


class FormatReceiptTestCase(unittest.TestCase):
    def test_valid_receipt_format(self):
        receipt = format_receipt("latte", 2)
        self.assertRegex(
            receipt,
            r"---Чек Coffee---\nНапиток: latte\nКоличество: 2\nИтого: 560 руб\.",
        )

    def test_empty_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("raf", 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)

    def test_float_quantity_rejected(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", 1.5)

    def test_non_string_drink_rejected(self):
        with self.assertRaises(TypeError):
            format_receipt(123, 1)


if __name__ == "__main__":
    unittest.main()