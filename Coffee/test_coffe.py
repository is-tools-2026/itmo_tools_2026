"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""
import string
from unittest.mock import patch
import unittest
from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt
)   

# Пример
class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_empty_name(self):
       with self.assertRaises(ValueError):
           get_price(5)

class CalculateOrderTotalTestCase(unittest.TestCase):

    def test_for_three_drinks(self):
        self.assertEqual(calculate_order_total(3,150),450)
    
    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0,150), 0)
    
    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(3, -150)

    def test_quantity_as_string(self):
        with self.assertRaises(TypeError):
            calculate_order_total("3", 150)

    def test_fractional_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, 150.5)

    def test_boolean_quantity(self):
        with self.assertRaises(TypeError):
            calculate_order_total(True, 150)

    def test_boolean_price(self):
        with self.assertRaises(TypeError):
            calculate_order_total(3, True)


class MostExpensiveDrinkTestCase(unittest.TestCase):
    def test_most_expensive_drink_in_default_menu(self):
        self.assertEqual(get_most_expensive_drink(), ("latte", 280))

    def test_most_expensive_drink_in_alternative_menu(self):
        with patch("coffee.MENU", {"latte": 150, "tea": 200, "espresso": 180}):
            self.assertEqual(get_most_expensive_drink(), ("tea", 200))

    def test_empty_menu(self):
        with patch("coffee.MENU", {}):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_contains_only_latin_letters_and_digits(self):
        allowed = set(string.ascii_letters + string.digits)
        self.assertFalse(set(generate_wifi_password()) - allowed)

    def test_contains_uppercase_lowercase_and_digit(self):
        password = generate_wifi_password()
        self.assertTrue(any(char in string.ascii_uppercase for char in password))
        self.assertTrue(any(char in string.ascii_lowercase for char in password))
        self.assertTrue(any(char in string.digits for char in password))

    def test_length_below_minimum(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_fractional_length(self):
        with self.assertRaises(TypeError):
            generate_wifi_password(7.5)

class FormatReceiptTestCase(unittest.TestCase):
    def test_format_and_total(self):
        self.assertRegex(
        format_receipt("latte", 2),
        r"\AЧек CampusCoffee\r?\n"
        r"Напиток: latte\r?\n"
        r"Количество: 2\r?\n"
        r"Итого: 560 руб\.(?:\r?\n)?\Z",
    )

    def test_zero_quantity(self):
        receipt = format_receipt("espresso", 0).splitlines()
        self.assertIn("Количество: 0", receipt)
        self.assertIn("Итого: 0 руб.", receipt)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", -1)

    def test_empty_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_list_as_drink_name(self):
        with self.assertRaises(ValueError):
            format_receipt(["espresso"], 1)

    def test_quantity_as_string(self):
        with self.assertRaises(TypeError):
            format_receipt("espresso", "2")

    def test_fractional_quantity(self):
        with self.assertRaises(TypeError):
            format_receipt("espresso", 1.5)



if __name__ == "__main__":
    unittest.main()