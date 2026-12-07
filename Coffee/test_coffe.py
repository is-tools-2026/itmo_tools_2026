"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».

Запуск из каталога Coffee:
    python -m unittest test_coffe.py
"""

import re
import string
import unittest

from coffee import (
    MENU,
    calculate_order_total,
    format_receipt,
    generate_wifi_password,
    get_most_expensive_drink,
    get_price,
)


class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_latte_price(self):
        self.assertEqual(get_price("latte"), 280)

    def test_every_menu_price_is_positive(self):
        for drink, price in MENU.items():
            self.assertEqual(get_price(drink), price)
            self.assertTrue(get_price(drink) > 0)

    def test_unknown_drink(self):
        with self.assertRaisesRegex(ValueError, "не найден"):
            get_price("unknown_drink")

    def test_unicode_name(self):
        with self.assertRaisesRegex(ValueError, "не найден"):
            get_price("латте")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_blank_name(self):
        with self.assertRaises(ValueError):
            get_price("   ")

    def test_non_string_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_none_name(self):
        with self.assertRaises(ValueError):
            get_price(None)


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_regular_order(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_large_quantity(self):
        self.assertEqual(calculate_order_total(10000, 150), 1500000)
        self.assertIsInstance(calculate_order_total(10000, 150), int)

    def test_single_item(self):
        self.assertEqual(calculate_order_total(1, 150), 150)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_total_matches_multiplication(self):
        self.assertAlmostEqual(calculate_order_total(2, 220), 440.0, places=2)

    def test_result_is_not_text(self):
        self.assertFalse(isinstance(calculate_order_total(2, 150), str))

    def test_negative_quantity(self):
        with self.assertRaisesRegex(ValueError, "отрицательн"):
            calculate_order_total(-1, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -10)

    def test_string_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total("latte", 5)

    def test_float_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(1.5, 200)

    def test_bool_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(True, 150)

    def test_none_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, None)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_latte_is_most_expensive(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_result_is_pair_from_menu(self):
        name, price = get_most_expensive_drink()
        self.assertTrue(name in MENU)
        self.assertEqual(price, MENU[name])

    def test_price_is_not_below_others(self):
        _, price = get_most_expensive_drink()
        self.assertFalse(any(other > price for other in MENU.values()))

    def test_invalid_price_in_menu(self):
        saved = MENU["tea"]
        MENU["tea"] = -5
        try:
            with self.assertRaisesRegex(ValueError, "Некорректная цена"):
                get_most_expensive_drink()
        finally:
            MENU["tea"] = saved

    def test_empty_menu(self):
        saved = dict(MENU)
        MENU.clear()
        try:
            with self.assertRaises(ValueError) as caught:
                get_most_expensive_drink()
            self.assertIn("пуст", str(caught.exception).lower())
        finally:
            MENU.update(saved)


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        password = generate_wifi_password()
        self.assertEqual(len(password), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_exact_minimum_length(self):
        self.assertEqual(len(generate_wifi_password(8)), 8)

    def test_contains_required_groups(self):
        password = generate_wifi_password(10)
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))

    def test_only_latin_letters_and_digits(self):
        password = generate_wifi_password(16)
        allowed = string.ascii_letters + string.digits
        self.assertTrue(all(char in allowed for char in password))
        self.assertFalse(any(char in string.punctuation or char.isspace() for char in password))

    def test_requirements_hold_for_many_passwords(self):
        allowed = set(string.ascii_letters + string.digits)
        for length in (8, 9, 15):
            password = generate_wifi_password(length)
            self.assertEqual(len(password), length)
            self.assertTrue(set(password) <= allowed)
            self.assertTrue(any(char.islower() for char in password))
            self.assertTrue(any(char.isupper() for char in password))
            self.assertTrue(any(char.isdigit() for char in password))

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-3)

    def test_string_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("8")

    def test_float_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(8.0)

    def test_bool_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(True)

    def test_none_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(None)


class FormatReceiptTestCase(unittest.TestCase):
    def test_receipt_matches_documented_format(self):
        receipt = format_receipt("latte", 2)
        pattern = (
            r"^Чек CampusCoffee\n"
            r"Напиток: latte\n"
            r"Количество: 2\n"
            r"Итого: 560 руб\.\n$"
        )
        self.assertRegex(receipt, pattern)
        self.assertEqual(receipt, re.fullmatch(pattern, receipt).group(0))

    def test_espresso_total(self):
        receipt = format_receipt("espresso", 1)
        self.assertIn("Напиток: espresso", receipt)
        self.assertIn("Количество: 1", receipt)
        self.assertIn("Итого: 150 руб.", receipt)

    def test_zero_quantity(self):
        receipt = format_receipt("tea", 0)
        self.assertIn("Количество: 0", receipt)
        self.assertIn("Итого: 0 руб.", receipt)
        self.assertTrue(receipt.startswith("Чек CampusCoffee"))

    def test_header_is_campus_coffee(self):
        self.assertTrue(format_receipt("americano", 1).startswith("Чек CampusCoffee"))
        self.assertFalse("---Чек Coffee---" in format_receipt("americano", 1))

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_blank_name(self):
        with self.assertRaises(ValueError):
            format_receipt("   ", 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("margarita", 1)

    def test_non_string_drink(self):
        with self.assertRaises(ValueError):
            format_receipt(5, 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_string_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", "2")

    def test_float_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 1.5)

    def test_bool_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", True)

    def test_none_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", None)


if __name__ == "__main__":
    unittest.main()
