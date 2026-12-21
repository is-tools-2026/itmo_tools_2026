"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».

Запуск:
    python -m unittest test_coffe.py -v
"""

import string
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


# ============================================================
# get_price
# ============================================================
class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_all_menu_items(self):
        # каждый напиток из меню возвращает свою цену
        for name, price in MENU.items():
            with self.subTest(drink=name):
                self.assertEqual(get_price(name), price)

    def test_price_is_positive_int(self):
        for name in MENU:
            with self.subTest(drink=name):
                self.assertIsInstance(get_price(name), int)
                self.assertTrue(get_price(name) > 0)

    def test_average_price(self):
        average = sum(get_price(name) for name in MENU) / len(MENU)
        self.assertAlmostEqual(average, 203.3333, places=3)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_int_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_none_name(self):
        with self.assertRaises(ValueError):
            get_price(None)

    def test_unhashable_name(self):
        # список нельзя использовать как ключ словаря: ждём ValueError, а не TypeError
        with self.assertRaises(ValueError):
            get_price(["latte"])

    def test_wrong_case(self):
        with self.assertRaises(ValueError):
            get_price("Latte")

    def test_spaces_around_name(self):
        with self.assertRaises(ValueError):
            get_price(" latte ")


# ============================================================
# calculate_order_total
# ============================================================
class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_normal_order(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_single_drink(self):
        self.assertEqual(calculate_order_total(1, 150), 150)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(5, 0), 0)

    def test_big_numbers(self):
        self.assertEqual(calculate_order_total(1000, 280), 280000)

    def test_result_is_int(self):
        self.assertIsInstance(calculate_order_total(2, 100), int)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 280)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -280)

    def test_string_quantity(self):
        # 'latte' * 5 в Python не падает, а возвращает 'latte' * 5, это баг
        with self.assertRaises(TypeError):
            calculate_order_total("latte", 5)

    def test_string_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, "280")

    def test_float_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(1.5, 280)

    def test_none_values(self):
        with self.assertRaises(TypeError):
            calculate_order_total(None, 280)
        with self.assertRaises(TypeError):
            calculate_order_total(3, None)

    def test_bool_quantity(self):
        # True это 1 в Python, но количество напитков булевым быть не должно
        with self.assertRaises(TypeError):
            calculate_order_total(True, 280)


# ============================================================
# get_most_expensive_drink
# ============================================================
class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_default_menu(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_returns_tuple(self):
        result = get_most_expensive_drink()
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)

    def test_price_is_max(self):
        _, price = get_most_expensive_drink()
        self.assertTrue(price == max(MENU.values()))

    def test_price_not_below_any_drink(self):
        _, price = get_most_expensive_drink()
        for name in MENU:
            with self.subTest(drink=name):
                self.assertFalse(get_price(name) > price)

    def test_new_expensive_drink(self):
        with patch.dict(coffee.MENU, {"gold_coffee": 999}):
            self.assertEqual(get_most_expensive_drink(), ("gold_coffee", 999))

    def test_empty_menu(self):
        with patch.dict(coffee.MENU, {}, clear=True):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


# ============================================================
# generate_wifi_password
# ============================================================
class GenerateWifiPasswordTestCase(unittest.TestCase):
    ATTEMPTS = 200  # пароль случайный, поэтому проверяем много раз

    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        for length in (8, 9, 12, 32, 100):
            with self.subTest(length=length):
                self.assertEqual(len(generate_wifi_password(length)), length)

    def test_returns_string(self):
        self.assertIsInstance(generate_wifi_password(), str)

    def test_only_latin_letters_and_digits(self):
        allowed = set(string.ascii_letters + string.digits)
        for _ in range(self.ATTEMPTS):
            password = generate_wifi_password()
            self.assertTrue(set(password) <= allowed)

    def test_has_uppercase_lowercase_digit(self):
        for _ in range(self.ATTEMPTS):
            password = generate_wifi_password(8)
            self.assertTrue(any(c in string.ascii_uppercase for c in password))
            self.assertTrue(any(c in string.ascii_lowercase for c in password))
            self.assertTrue(any(c in string.digits for c in password))

    def test_passwords_are_random(self):
        passwords = {generate_wifi_password() for _ in range(50)}
        self.assertTrue(len(passwords) > 1)

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_and_negative_length(self):
        for length in (0, -1, -100):
            with self.subTest(length=length):
                with self.assertRaises(ValueError):
                    generate_wifi_password(length)

    def test_string_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("8")

    def test_float_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(8.0)

    def test_none_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(None)


# ============================================================
# format_receipt
# ============================================================
class FormatReceiptTestCase(unittest.TestCase):
    def test_receipt_format(self):
        expected = (
            r"^Чек CampusCoffee\n"
            r"Напиток: latte\n"
            r"Количество: 2\n"
            r"Итого: 560 руб\.$"
        )
        self.assertRegex(format_receipt("latte", 2), expected)

    def test_receipt_contains_data(self):
        receipt = format_receipt("espresso", 3)
        self.assertIn("Напиток: espresso", receipt)
        self.assertIn("Количество: 3", receipt)
        self.assertIn("Итого: 450 руб.", receipt)

    def test_receipt_is_string(self):
        self.assertIsInstance(format_receipt("tea", 1), str)

    def test_zero_quantity(self):
        self.assertIn("Итого: 0 руб.", format_receipt("tea", 0))

    def test_total_matches_calculation(self):
        for name in MENU:
            with self.subTest(drink=name):
                total = calculate_order_total(4, get_price(name))
                self.assertIn(f"Итого: {total} руб.", format_receipt(name, 4))

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_none_name(self):
        with self.assertRaises(ValueError):
            format_receipt(None, 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("pizza", 1)

    def test_wrong_case_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("Latte", 1)

    def test_unhashable_name(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte"], 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_string_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "2")

    def test_float_quantity(self):
        # 1.5 напитка не бывает, а чек сейчас выдаёт "Итого: 420.0"
        with self.assertRaises(TypeError):
            format_receipt("latte", 1.5)

    def test_none_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", None)


class AdditionalGetPriceTestCase(unittest.TestCase):
    def test_exact_menu_prices(self):
        expected = {"espresso": 150, "capuccino": 250, "latte": 280,
                    "americano": 200, "tea": 120, "hot_chocolate": 220}
        for name, price in expected.items():
            with self.subTest(name=name):
                self.assertEqual(get_price(name), price)

    def test_whitespace_name(self):
        with self.assertRaises(ValueError):
            get_price("   ")

    def test_numeric_names(self):
        for name in (0, -1, 1.5, True, False):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    get_price(name)

    def test_container_names(self):
        for name in ([], {}, {"latte"}, ("latte",)):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    get_price(name)

    def test_bytes_name(self):
        with self.assertRaises(ValueError):
            get_price(b"latte")


class AdditionalCalculateOrderTotalTestCase(unittest.TestCase):
    def test_both_zero(self):
        self.assertEqual(calculate_order_total(0, 0), 0)

    def test_both_negative(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-2, -150)

    def test_zero_quantity_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(0, -150)

    def test_negative_quantity_zero_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 0)

    def test_float_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(2, 150.0)

    def test_boolean_price(self):
        for price in (True, False):
            with self.subTest(price=price):
                with self.assertRaises(TypeError):
                    calculate_order_total(2, price)

    def test_empty_string_values(self):
        for args in (("", 150), (2, "")):
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    calculate_order_total(*args)

    def test_container_values(self):
        for args in (([], 150), (2, {})):
            with self.subTest(args=args):
                with self.assertRaises(TypeError):
                    calculate_order_total(*args)


class AdditionalMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_single_item(self):
        with patch.dict(coffee.MENU, {"tea": 120}, clear=True):
            self.assertTupleEqual(get_most_expensive_drink(), ("tea", 120))

    def test_unsorted_menu(self):
        with patch.dict(coffee.MENU, {"low": 1, "high": 999, "middle": 100}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("high", 999))

    def test_equal_maximum_prices(self):
        with patch.dict(coffee.MENU, {"tea": 120, "espresso": 120}, clear=True):
            name, price = get_most_expensive_drink()
            self.assertIn(name, ("tea", "espresso"))
            self.assertEqual(price, 120)

    def test_zero_price(self):
        with patch.dict(coffee.MENU, {"water": 0}, clear=True):
            self.assertEqual(get_most_expensive_drink(), ("water", 0))


class AdditionalWifiPasswordTestCase(unittest.TestCase):
    def test_boolean_length(self):
        for length in (True, False):
            with self.subTest(length=length):
                with self.assertRaises(TypeError):
                    generate_wifi_password(length)

    def test_empty_string_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password("")

    def test_container_length(self):
        for length in ([], {}):
            with self.subTest(length=length):
                with self.assertRaises(TypeError):
                    generate_wifi_password(length)

    def test_short_positive_lengths(self):
        for length in (1, 3, 7):
            with self.subTest(length=length):
                with self.assertRaises(ValueError):
                    generate_wifi_password(length)

    def test_composition_for_custom_lengths(self):
        for length in (8, 9, 32, 128):
            with self.subTest(length=length):
                password = generate_wifi_password(length)
                self.assertEqual(len(password), length)
                self.assertRegex(password, r"\A[A-Za-z0-9]+\Z")
                self.assertTrue(any(c in string.ascii_lowercase for c in password))
                self.assertTrue(any(c in string.ascii_uppercase for c in password))
                self.assertTrue(any(c in string.digits for c in password))
                self.assertFalse(any(c.isspace() for c in password))


class AdditionalFormatReceiptTestCase(unittest.TestCase):
    def test_exact_receipt(self):
        self.assertEqual(format_receipt("tea", 2),
                         "Чек CampusCoffee\nНапиток: tea\nКоличество: 2\nИтого: 240 руб.")

    def test_receipt_has_four_lines(self):
        receipt = format_receipt("latte", 1)
        self.assertEqual(len(receipt.splitlines()), 4)
        self.assertFalse(receipt.endswith("\n"))

    def test_boolean_quantity(self):
        for quantity in (True, False):
            with self.subTest(quantity=quantity):
                with self.assertRaises(TypeError):
                    format_receipt("latte", quantity)

    def test_empty_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", "")

    def test_container_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", [])

    def test_whitespace_name(self):
        with self.assertRaises(ValueError):
            format_receipt("   ", 1)

    def test_invalid_name_types(self):
        for name in (0, -1, True, {}, b"tea"):
            with self.subTest(name=name):
                with self.assertRaises(ValueError):
                    format_receipt(name, 1)

    def test_zero_quantity_exact_receipt(self):
        self.assertEqual(format_receipt("espresso", 0),
                         "Чек CampusCoffee\nНапиток: espresso\nКоличество: 0\nИтого: 0 руб.")


if __name__ == "__main__":
    unittest.main()
