import string
import sys
import unittest
from pathlib import Path

COFFEE_DIR = Path(__file__).resolve().parent
if str(COFFEE_DIR) not in sys.path:
    sys.path.insert(0, str(COFFEE_DIR))

try:
    from coffee import (
        calculate_order_total,
        format_receipt,
        generate_wifi_password,
        get_most_expensive_drink,
        get_price,
    )
except ImportError:
    from Coffee.coffee import (
        calculate_order_total,
        format_receipt,
        generate_wifi_password,
        get_most_expensive_drink,
        get_price,
    )


class CoffeeTestCase(unittest.TestCase):
    """Unit-тесты модуля вузовской кофейни."""

    def test_get_price_success(self):
        self.assertEqual(get_price("espresso"), 150)
        self.assertEqual(get_price("latte"), 280)

    def test_get_price_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_get_price_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_get_price_invalid_type(self):
        with self.assertRaises(TypeError):
            get_price(5)

    def test_calculate_order_total_success(self):
        self.assertEqual(calculate_order_total(3, 280), 840)
        self.assertAlmostEqual(calculate_order_total(1.5, 100), 150.0)

    def test_calculate_order_total_zero(self):
        self.assertEqual(calculate_order_total(0, 280), 0)
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_calculate_order_total_negative(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 280)
        with self.assertRaises(ValueError):
            calculate_order_total(3, -200)

    def test_calculate_order_total_invalid_type(self):
        with self.assertRaises(TypeError):
            calculate_order_total("3", 280)
        with self.assertRaises(TypeError):
            calculate_order_total(3, "280")

    def test_get_most_expensive_drink(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_generate_wifi_password_default_length(self):
        password = generate_wifi_password()
        self.assertEqual(len(password), 8)

    def test_generate_wifi_password_custom_length(self):
        password = generate_wifi_password(length=12)
        self.assertEqual(len(password), 12)

    def test_generate_wifi_password_charset_and_rules(self):
        password = generate_wifi_password(length=10)
        allowed = string.ascii_letters + string.digits
        self.assertTrue(all(ch in allowed for ch in password))
        self.assertTrue(any(ch in string.ascii_uppercase for ch in password))
        self.assertTrue(any(ch in string.ascii_lowercase for ch in password))
        self.assertTrue(any(ch in string.digits for ch in password))

    def test_generate_wifi_password_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(length=5)

    def test_generate_wifi_password_invalid_type(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(length="8")

    def test_format_receipt_success(self):
        receipt = format_receipt("latte", 2)
        self.assertRegex(
            receipt,
            r"Чек CampusCoffee\nНапиток: latte\nКоличество: 2\nИтого: 560 руб\.",
        )

    def test_format_receipt_edge_cases(self):
        with self.assertRaises(ValueError):
            format_receipt("", 2)
        with self.assertRaises(ValueError):
            format_receipt("cappuccino_typo", 2)
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)
        with self.assertRaises(TypeError):
            format_receipt(5, 2)
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")


if __name__ == "main":
    unittest.main()