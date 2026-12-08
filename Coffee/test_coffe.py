import string
import unittest
from unittest.mock import patch

import coffee


class CoffeeTests(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(coffee.get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(coffee.get_price("capuccino"), 250)

    def test_invalid_drink(self):
        for name in ("", "unknown", 5):
            with self.subTest(name=name), self.assertRaises(ValueError):
                coffee.get_price(name)

    def test_order_total(self):
        self.assertEqual(coffee.calculate_order_total(2, 280), 560)
        self.assertEqual(coffee.calculate_order_total(0, 280), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            coffee.calculate_order_total(-1, 280)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            coffee.calculate_order_total(2, -10)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            coffee.calculate_order_total("latte", 5)

    def test_most_expensive_drink(self):
        self.assertEqual(coffee.get_most_expensive_drink(), ("latte", 280))

    def test_empty_menu(self):
        with patch.dict(coffee.MENU, {}, clear=True):
            with self.assertRaises(ValueError):
                coffee.get_most_expensive_drink()

    def test_wifi_password(self):
        password = coffee.generate_wifi_password()
        self.assertEqual(len(password), 8)
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))
        self.assertFalse(set(password) - set(string.ascii_letters + string.digits))

    def test_wifi_password_length(self):
        self.assertEqual(len(coffee.generate_wifi_password(12)), 12)
        with self.assertRaises(ValueError):
            coffee.generate_wifi_password(7)

    def test_receipt(self):
        expected = "Чек CampusCoffee\nНапиток: latte\nКоличество: 2\nИтого: 560 руб."
        self.assertEqual(coffee.format_receipt("latte", 2).strip(), expected)

    def test_receipt_unknown_drink(self):
        with self.assertRaises(ValueError):
            coffee.format_receipt("unknown", 1)

    def test_receipt_negative_quantity(self):
        with self.assertRaises(ValueError):
            coffee.format_receipt("latte", -1)


if __name__ == "__main__":
    unittest.main()
