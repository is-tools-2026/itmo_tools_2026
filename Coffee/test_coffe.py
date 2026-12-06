import contextlib
import importlib
import io
import re
import unittest
from unittest.mock import patch

import coffee
from coffee import (
    MENU,
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt,
)


class ModuleTestCase(unittest.TestCase):
    def test_import_has_no_side_effects(self):
        buffer = io.StringIO()
        with contextlib.redirect_stdout(buffer):
            importlib.reload(coffee)
        self.assertEqual(buffer.getvalue(), "")


class GetPriceTestCase(unittest.TestCase):
    EXPECTED = {
        "espresso": 150,
        "capuccino": 250,
        "latte": 280,
        "americano": 200,
        "tea": 120,
        "hot_chocolate": 220,
    }

    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_all_menu_items(self):
        for name, price in self.EXPECTED.items():
            with self.subTest(drink=name):
                self.assertEqual(get_price(name), price)

    def test_price_is_int(self):
        self.assertIsInstance(get_price("latte"), int)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_none_name(self):
        with self.assertRaises(ValueError):
            get_price(None)

    def test_number_as_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_wrong_case(self):
        with self.assertRaises(ValueError):
            get_price("Espresso")

    def test_trailing_space(self):
        with self.assertRaises(ValueError):
            get_price("espresso ")

    def test_unhashable_name(self):
        with self.assertRaises(TypeError):
            get_price([])


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_three_lattes(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_one_item(self):
        self.assertEqual(calculate_order_total(1, 150), 150)

    def test_large_quantity(self):
        self.assertEqual(calculate_order_total(1000, 280), 280000)

    def test_returns_int(self):
        self.assertIsInstance(calculate_order_total(2, 120), int)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(0, 280)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, 280)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -100)

    def test_zero_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, 0)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total("3", 280)

    def test_swapped_arguments(self):
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_float_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(2.5, 280)

    def test_bool_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 280)

    def test_none_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(None, 280)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_latte_is_most_expensive(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_returns_tuple_of_two(self):
        result = get_most_expensive_drink()
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)

    def test_price_is_maximum(self):
        _, price = get_most_expensive_drink()
        self.assertEqual(price, max(MENU.values()))

    def test_new_more_expensive_drink(self):
        with patch.dict(coffee.MENU, {"gold_coffee": 9999}):
            self.assertEqual(get_most_expensive_drink(), ("gold_coffee", 9999))

    def test_tie_in_prices(self):
        with patch("coffee.MENU", {"a": 100, "b": 100}):
            name, price = get_most_expensive_drink()
            self.assertIn(name, ("a", "b"))
            self.assertEqual(price, 100)

    def test_empty_menu(self):
        with patch("coffee.MENU", {}):
            with self.assertRaisesRegex(ValueError, "пусто"):
                get_most_expensive_drink()


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 10)

    def test_different_lengths(self):
        for length in (8, 12, 20):
            with self.subTest(length=length):
                self.assertEqual(len(generate_wifi_password(length)), length)

    def test_returns_str(self):
        self.assertIsInstance(generate_wifi_password(), str)

    def test_only_latin_letters_and_digits(self):
        for _ in range(300):
            self.assertRegex(generate_wifi_password(), r"^[A-Za-z0-9]+$")

    def test_has_upper_lower_digit(self):
        for _ in range(300):
            pwd = generate_wifi_password()
            self.assertTrue(any(c.isupper() for c in pwd))
            self.assertTrue(any(c.islower() for c in pwd))
            self.assertTrue(any(c.isdigit() for c in pwd))

    def test_passwords_are_different(self):
        self.assertNotEqual(generate_wifi_password(16), generate_wifi_password(16))

    def test_length_boundary_ok(self):
        self.assertEqual(len(generate_wifi_password(8)), 8)

    def test_length_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_length_zero(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_length_negative(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)

    def test_length_string(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("10")

    def test_length_float(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(8.5)

    def test_length_none(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(None)

    def test_length_bool(self):
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password(True)


class FormatReceiptTestCase(unittest.TestCase):
    def test_receipt_lines(self):
        receipt = format_receipt("latte", 1)
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 1", receipt)
        self.assertIn("Итого: 280 руб.", receipt)

    def test_receipt_regex(self):
        receipt = format_receipt("espresso", 2)
        pattern = r"Напиток: espresso\nКоличество: 2\nИтого: 300 руб\."
        self.assertRegex(receipt, pattern)

    def test_receipt_total_is_correct(self):
        receipt = format_receipt("tea", 5)
        match = re.search(r"Итого: (\d+) руб\.", receipt)
        self.assertIsNotNone(match)
        self.assertEqual(int(match.group(1)), 600)

    def test_returns_str(self):
        self.assertIsInstance(format_receipt("tea", 1), str)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_none_name(self):
        with self.assertRaises(ValueError):
            format_receipt(None, 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("borscht", 1)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")

    def test_none_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", None)

    def test_float_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", 2.5)

    def test_bool_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", True)


if __name__ == "__main__":
    unittest.main()