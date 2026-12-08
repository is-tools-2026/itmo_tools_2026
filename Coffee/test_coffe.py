
import unittest
import string
from unittest.mock import patch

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

    def test_latte_price(self):
        self.assertEqual(get_price("latte"), 280)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_list_name(self):
        with self.assertRaises(ValueError):
            get_price(["latte"])


class OrderTotalTestCase(unittest.TestCase):

    def test_normal_order(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_decimal_price(self):
        self.assertAlmostEqual(
            calculate_order_total(3, 99.9), 299.7
        )

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 280)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(3, -280)

    def test_string_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total("latte", 5)

    def test_string_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(3, "280")

    def test_fractional_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(1.5, 280)


class MostExpensiveDrinkTestCase(unittest.TestCase):

    def test_most_expensive(self):
        self.assertEqual(
            get_most_expensive_drink(), ("latte", 280)
        )

    def test_return_type(self):
        self.assertIsInstance(
            get_most_expensive_drink(), tuple
        )

    def test_empty_menu(self):
        with patch("coffee.MENU", {}):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class WifiPasswordTestCase(unittest.TestCase):

    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_password_format(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))

        allowed = string.ascii_letters + string.digits
        self.assertFalse(
            any(c not in allowed for c in password)
        )

    def test_short_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-8)

    def test_invalid_length_type(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("8")


class ReceiptTestCase(unittest.TestCase):

    def test_receipt_content(self):
        receipt = format_receipt("latte", 3)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 3", receipt)
        self.assertIn("Итого: 840 руб.", receipt)

    def test_receipt_format(self):
        receipt = format_receipt("espresso", 2)
        self.assertRegex(receipt, r"Итого: 300 руб\.")

    def test_receipt_title(self):
        self.assertIn(
            "Чек CampusCoffee", format_receipt("latte", 1)
        )

    def test_zero_quantity(self):
        self.assertIn(
            "Итого: 0 руб.", format_receipt("latte", 0)
        )

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown", 1)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_invalid_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", "2")

    def test_fractional_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 1.5)


if __name__ == "__main__":
    unittest.main()
