import re
import string
import subprocess
import sys
import unittest
from pathlib import Path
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
    def test_prices_from_menu(self):
        for name, price in (("espresso", 150), ("capuccino", 250), ("tea", 120)):
            with self.subTest(name=name):
                actual = get_price(name)
                self.assertIsInstance(actual, int)
                self.assertEqual(actual, price)

    def test_unknown_drink(self):
        with self.assertRaisesRegex(ValueError, "не найден в меню"):
            get_price("mocha")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_wrong_name_type(self):
        for name in (5, None, ["latte"]):
            with self.subTest(name=name), self.assertRaisesRegex(ValueError, "строкой"):
                get_price(name)


class OrderTotalTestCase(unittest.TestCase):
    def test_total_for_multiple_drinks(self):
        total = calculate_order_total(3, 280)
        self.assertIsInstance(total, int)
        self.assertEqual(total, 840)

    def test_zero_quantity_or_price(self):
        for quantity, price in ((0, 150), (2, 0), (0, 0)):
            with self.subTest(quantity=quantity, price=price):
                self.assertEqual(calculate_order_total(quantity, price), 0)

    def test_total_for_large_order(self):
        self.assertEqual(calculate_order_total(10_000, 280), 2_800_000)

    def test_total_in_thousands_of_rubles(self):
        total = calculate_order_total(3, 150)
        self.assertAlmostEqual(total / 1000, 0.45, places=7)

    def test_negative_quantity(self):
        with self.assertRaisesRegex(ValueError, "Количество.*отрицательным"):
            calculate_order_total(-1, 150)

    def test_negative_price(self):
        with self.assertRaisesRegex(ValueError, "Цена.*отрицательной"):
            calculate_order_total(2, -150)

    def test_wrong_quantity_type(self):
        for quantity in ("2", 1.5, True, None):
            with self.subTest(quantity=quantity), self.assertRaisesRegex(ValueError, "Количество.*целым"):
                calculate_order_total(quantity, 150)

    def test_wrong_price_type(self):
        for price in ("150", 149.5, False, None):
            with self.subTest(price=price), self.assertRaisesRegex(ValueError, "Цена.*целым"):
                calculate_order_total(2, price)


class MostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink(self):
        drink = get_most_expensive_drink()
        self.assertIsInstance(drink, tuple)
        self.assertEqual(drink, ("latte", 280))

    def test_menu_with_one_drink(self):
        with patch.dict(MENU, {"tea": 120}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("tea", 120))

    def test_empty_menu(self):
        with patch.dict(MENU, clear=True):
            with self.assertRaisesRegex(ValueError, "Меню пустое"):
                get_most_expensive_drink()


class WifiPasswordTestCase(unittest.TestCase):
    def test_default_password(self):
        password = generate_wifi_password()
        self.assertIsInstance(password, str)
        self.assertEqual(len(password), 8)
        self.assertFalse(set(password) - set(string.ascii_letters + string.digits))
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))

    def test_custom_length(self):
        self.assertRegex(generate_wifi_password(16), r"^[A-Za-z0-9]{16}$")

    def test_length_below_minimum(self):
        for length in (7, 0, -1):
            with self.subTest(length=length), self.assertRaisesRegex(ValueError, "не меньше 8"):
                generate_wifi_password(length)

    def test_wrong_length_type(self):
        for length in ("8", 8.5, True, None):
            with self.subTest(length=length), self.assertRaisesRegex(ValueError, "целым числом"):
                generate_wifi_password(length)


class FormatReceiptTestCase(unittest.TestCase):
    def test_receipt_lines_and_total(self):
        receipt = format_receipt("latte", 2)
        self.assertIsInstance(receipt, str)
        self.assertIn("Напиток:", receipt)
        self.assertRegex(
            receipt,
            re.compile(r"\A\n---Чек Coffee---\nНапиток: latte\nКоличество: 2\nИтого: 560 руб\.\n\Z"),
        )

    def test_zero_quantity(self):
        receipt = format_receipt("tea", 0)
        self.assertIn("Количество: 0\n", receipt)
        self.assertTrue(receipt.endswith("Итого: 0 руб.\n"))

    def test_unknown_or_empty_drink(self):
        for name in ("mocha", ""):
            with self.subTest(name=name), self.assertRaises(ValueError):
                format_receipt(name, 1)

    def test_wrong_drink_type(self):
        with self.assertRaisesRegex(ValueError, "строкой"):
            format_receipt(["latte"], 1)

    def test_negative_quantity(self):
        with self.assertRaisesRegex(ValueError, "Количество.*отрицательным"):
            format_receipt("tea", -1)

    def test_wrong_quantity_type(self):
        for quantity in (1.5, "2", True, None):
            with self.subTest(quantity=quantity), self.assertRaisesRegex(ValueError, "Количество.*целым"):
                format_receipt("tea", quantity)


class ImportTestCase(unittest.TestCase):
    def test_import_has_no_output(self):
        result = subprocess.run(
            [sys.executable, "-c", "import coffee"],
            cwd=Path(__file__).resolve().parent,
            capture_output=True,
            text=True,
            check=True,
        )
        self.assertEqual(result.stdout, "")


if __name__ == "__main__":
    unittest.main()
