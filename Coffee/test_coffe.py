import string
import unittest
from unittest.mock import patch

from coffee import (
    MENU,
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
    get_price,
)


class GetPriceTestCase(unittest.TestCase):
    def test_get_price_espresso(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_get_price_capuccino(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_get_price_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_get_price_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_get_price_invalid_type(self):
        for name in (5, []):
            with self.subTest(name=name), self.assertRaises(ValueError):
                get_price(name)


class OrderTotalTestCase(unittest.TestCase):
    def test_calculate_order_total_regular_order(self):
        total = calculate_order_total(3, 280)
        self.assertIsInstance(total, int)
        self.assertAlmostEqual(total, 840)

    def test_calculate_order_total_zero(self):
        self.assertEqual(calculate_order_total(0, 280), 0)
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_calculate_order_total_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)

    def test_calculate_order_total_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_calculate_order_total_invalid_type(self):
        for quantity, price in (("2", 150), (2, "150"), (True, 150), (2, 1.5)):
            with self.subTest(quantity=quantity, price=price), self.assertRaises(ValueError):
                calculate_order_total(quantity, price)


class MostExpensiveDrinkTestCase(unittest.TestCase):
    def test_get_most_expensive_drink_regular_menu(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_get_most_expensive_drink_one_item(self):
        with patch.dict(MENU, {"tea": 120}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("tea", 120))

    def test_get_most_expensive_drink_empty_menu(self):
        with patch.dict(MENU, clear=True), self.assertRaisesRegex(ValueError, "Меню пустое"):
            get_most_expensive_drink()


class WifiPasswordTestCase(unittest.TestCase):
    def test_generate_wifi_password_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_generate_wifi_password_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_generate_wifi_password_character_rules(self):
        password = generate_wifi_password()
        allowed = string.ascii_letters + string.digits
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))
        self.assertFalse(any(char not in allowed for char in password))

    def test_generate_wifi_password_too_short(self):
        for length in (7, 0, -1):
            with self.subTest(length=length), self.assertRaises(ValueError):
                generate_wifi_password(length)

    def test_generate_wifi_password_invalid_type(self):
        for length in ("8", 8.5):
            with self.subTest(length=length), self.assertRaises(ValueError):
                generate_wifi_password(length)


class ReceiptTestCase(unittest.TestCase):
    def test_format_receipt_regular_order(self):
        self.assertEqual(
            format_receipt("latte", 2).splitlines(),
            ["", "Чек CampusCoffee", "Напиток: latte", "Количество: 2", "Итого: 560 руб."],
        )

    def test_format_receipt_zero_quantity(self):
        receipt = format_receipt("tea", 0)
        self.assertIn("Количество: 0", receipt)
        total_label, total = receipt.splitlines()[-1].split(" ", 1)
        self.assertEqual(total_label, "Итого:")
        self.assertEqual(total, "0 руб.")

    def test_format_receipt_invalid_drink(self):
        for name in ("", "unknown_drink", ["tea"]):
            with self.subTest(name=name), self.assertRaises(ValueError):
                format_receipt(name, 1)

    def test_format_receipt_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_format_receipt_invalid_quantity_type(self):
        for quantity in ("2", 1.5, True):
            with self.subTest(quantity=quantity), self.assertRaises(ValueError):
                format_receipt("latte", quantity)


if __name__ == "__main__":
    unittest.main()
