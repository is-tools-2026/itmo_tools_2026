"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest

from coffee import (
    MENU,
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

    def test_integer_name(self):
       with self.assertRaises(ValueError):
           get_price(5)

class Calculate_order_totalTestCase(unittest.TestCase):
    def test_normal_case(self):
        self.assertEqual(calculate_order_total(3, 150), 450)

    def test_zero_quantity(self):
        self.assertEqual(calculate_order_total(0, 150), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(3, 0), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 250)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -100)
    
    def test_string_quantity_should_raise(self):
        with self.assertRaises((ValueError, TypeError)):
            calculate_order_total("3", 280)

    def test_float_quantity_should_raise(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2.5, 280)

class Get_most_expensive_drinkTestCase(unittest.TestCase):
    def test_returns_latte(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_result_in_menu(self):
        name, price = get_most_expensive_drink()
        self.assertTrue(name in MENU)
        self.assertEqual(MENU[name], price)

    def test_is_max(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(price, max(MENU.values()))

class Generate_wifi_passwordTestCase(unittest.TestCase):
    def test_default_length(self):
        password = generate_wifi_password()
        self.assertEqual(len(password), 8)

    def test_custom_length(self):
        password = generate_wifi_password(12)
        self.assertEqual(len(password), 12)

    def test_only_letters_and_digits(self):
        password = generate_wifi_password(10)
        self.assertTrue(password.isalnum())
        self.assertTrue(password.isascii())
    
    def test_has_lowercase(self):
        password = generate_wifi_password(8)
        self.assertTrue(any(c.islower() for c in password))

    def test_has_uppercase(self):
        password = generate_wifi_password(8)
        self.assertTrue(any(c.isupper() for c in password))

    def test_has_digit(self):
        password = generate_wifi_password(8)
        self.assertTrue(any(c.isdigit() for c in password))

    def test_too_short_raises(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_length_raises(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)

    def test_negative_length_raises(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-3)

    def test_string_length_should_raise(self):
        with self.assertRaises((ValueError, TypeError)):
            generate_wifi_password("8")

class Format_receiptTestCase(unittest.TestCase):
    def test_format_structure(self):
        text = format_receipt("espresso", 3)
        lines = [line.strip() for line in text.strip().splitlines()]

        self.assertEqual(lines[0], "---Чек Coffee---")
        self.assertEqual(lines[1], "Напиток: espresso")
        self.assertEqual(lines[2], "Количество: 3")
        self.assertEqual(lines[3], "Итого: 450 руб.")
    
    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("unknown_drink", 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_zero_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", 0)

    def test_string_quantity(self):
        with self.assertRaises((ValueError, TypeError)):
            format_receipt("latte", "2")

if __name__ == "__main__":
    unittest.main()