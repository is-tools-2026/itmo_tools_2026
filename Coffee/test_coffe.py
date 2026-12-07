"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import re
import string
import unittest
from unittest.mock import patch

import coffee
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

    def test_price_is_int(self):
        self.assertIsInstance(get_price("latte"), int)

    def test_all_menu_prices_positive(self):
        for name in MENU:
            with self.subTest(drink=name):
                self.assertGreater(get_price(name), 0)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_number_instead_of_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_none(self):
        with self.assertRaises(ValueError):
            get_price(None)

    def test_case_sensitive(self):
        with self.assertRaises(ValueError):
            get_price("Latte")

    def test_unhashable_type(self):

        with self.assertRaises(ValueError):
            get_price([])

    def test_menu_is_case_sensitive(self):
        self.assertFalse("Latte" in MENU)

    def test_average_price(self):
        avg = sum(MENU.values()) / len(MENU)
        self.assertAlmostEqual(avg, 203.33, places=2)


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_normal(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_one_item(self):
        self.assertEqual(calculate_order_total(1, 150), 150)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 150), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(5, 0), 0)

    def test_result_is_int(self):
        self.assertIsInstance(calculate_order_total(2, 100), int)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_swapped_arguments_drink_name(self):

        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("3", 100)

    def test_string_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, "100")

    def test_none_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(None, 100)

    def test_float_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(1.5, 100)

    def test_bool_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 100)


class MostExpensiveDrinkTestCase(unittest.TestCase):
    def test_result(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_returns_tuple(self):
        self.assertIsInstance(get_most_expensive_drink(), tuple)

    def test_price_is_max(self):
        name, price = get_most_expensive_drink()
        self.assertTrue(all(price >= p for p in MENU.values()))
        self.assertEqual(MENU[name], price)

    def test_changed_menu(self):
        with patch.dict(coffee.MENU, {"gold_coffee": 999}):
            self.assertEqual(get_most_expensive_drink(), ("gold_coffee", 999))

    def test_empty_menu(self):
        with patch.object(coffee, "MENU", {}):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class WifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_password_not_empty(self):
        self.assertTrue(generate_wifi_password())

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(20)), 20)

    def test_returns_str(self):
        self.assertIsInstance(generate_wifi_password(), str)

    def test_only_latin_letters_and_digits(self):
        allowed = set(string.ascii_letters + string.digits)
        for _ in range(200):
            self.assertTrue(set(generate_wifi_password()) <= allowed)

    def test_has_upper_lower_digit(self):
        for _ in range(200):
            pwd = generate_wifi_password()
            self.assertTrue(any(c.isupper() for c in pwd))
            self.assertTrue(any(c.islower() for c in pwd))
            self.assertTrue(any(c.isdigit() for c in pwd))

    def test_min_length_boundary(self):
        self.assertEqual(len(generate_wifi_password(8)), 8)

    def test_passwords_differ(self):
        self.assertGreater(len({generate_wifi_password() for _ in range(20)}), 1)

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_string_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("8")

    def test_none_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(None)

    def test_float_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(8.5)

    def test_bool_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(True)


class FormatReceiptTestCase(unittest.TestCase):
    def test_receipt_content(self):
        receipt = format_receipt("latte", 2)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertIn("Итого: 560 руб.", receipt)

    def test_receipt_regexp(self):
        receipt = format_receipt("espresso", 3)
        pattern = (r"Чек CampusCoffee\s+Напиток: espresso\s+"
                   r"Количество: 3\s+Итого: 450 руб\.")
        self.assertRegex(receipt, pattern)

    def test_receipt_title(self):

        self.assertIn("Чек CampusCoffee", format_receipt("tea", 1))

    def test_receipt_is_str(self):
        self.assertIsInstance(format_receipt("tea", 1), str)

    def test_total_matches_price(self):
        for name, price in MENU.items():
            with self.subTest(drink=name):
                self.assertIn(f"Итого: {price * 4} руб.", format_receipt(name, 4))

    def test_receipt_is_deterministic(self):
        self.assertEqual(format_receipt("tea", 1), format_receipt("tea", 1))

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_none_name(self):
        with self.assertRaises(ValueError):
            format_receipt(None, 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("borsch", 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")

    def test_float_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", 1.5)

    def test_none_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", None)

    def test_list_name(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte"], 1)


class ModuleTestCase(unittest.TestCase):
    def test_import_has_no_side_effects(self):
        import contextlib
        import importlib
        import io

        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            importlib.reload(coffee)
        self.assertEqual(buf.getvalue(), "")


if __name__ == "__main__":
    unittest.main()
