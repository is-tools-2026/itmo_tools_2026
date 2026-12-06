
import unittest
import string
from unittest.mock import patch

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

    def test_latte_price(self):
        self.assertEqual(get_price("latte"), 280)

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
            get_price([])


class CalculateOrderTotalTestCase(unittest.TestCase):

    def test_normal_order(self):
        self.assertEqual(calculate_order_total(2, 150), 300)

    def test_single_drink(self):
        self.assertEqual(calculate_order_total(1, 280), 280)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 150), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_string_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total("latte", 5)

    def test_string_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, "150")

    def test_fractional_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(1.5, 150)

    def test_decimal_price(self):
        self.assertAlmostEqual(
            calculate_order_total(3, 150.5), 451.5
        )


class MostExpensiveDrinkTestCase(unittest.TestCase):

    def test_most_expensive_drink(self):
        self.assertEqual(
            get_most_expensive_drink(), ("latte", 280)
        )

    def test_result_type(self):
        self.assertTrue(
            isinstance(get_most_expensive_drink(), tuple)
        )

    def test_single_drink(self):
        with patch("coffee.MENU", {"tea": 120}):
            self.assertEqual(
                get_most_expensive_drink(), ("tea", 120)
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

    def test_uppercase(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.isupper() for c in password))

    def test_lowercase(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.islower() for c in password))

    def test_digit(self):
        password = generate_wifi_password()
        self.assertTrue(any(c.isdigit() for c in password))

    def test_allowed_characters(self):
        password = generate_wifi_password()
        allowed = string.ascii_letters + string.digits
        self.assertFalse(any(c not in allowed for c in password))

    def test_short_password(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_string_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("8")

    def test_fractional_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(8.5)


class FormatReceiptTestCase(unittest.TestCase):

    def test_drink_name(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Напиток: latte", receipt)

    def test_quantity(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Количество: 2", receipt)

    def test_total(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Итого: 560 руб.", receipt)

    def test_zero_quantity(self):
        receipt = format_receipt("latte", 0)
        self.assertIn("Итого: 0 руб.", receipt)

    def test_receipt_header(self):
        receipt = format_receipt("latte", 1)
        self.assertIn("Чек CampusCoffee", receipt)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 2)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown", 2)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -2)

    def test_string_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", "2")

    def test_fractional_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 1.5)

    def test_receipt_format(self):
        receipt = format_receipt("latte", 2)
        self.assertRegex(receipt, r"Итого: \d+ руб\.")


if __name__ == "__main__":
    unittest.main()
