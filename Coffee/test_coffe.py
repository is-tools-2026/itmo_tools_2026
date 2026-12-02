"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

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


# Пример из методички, плюс проверка пустой строки и числа.
# Раньше оба теста назывались test_empty_name, и пустая строка не запускалась.
class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_all_drinks_from_menu(self):
        for name, price in MENU.items():
            self.assertEqual(get_price(name), price)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_number_instead_of_name(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_list_instead_of_name(self):
        with self.assertRaises(ValueError):
            get_price(["latte"])

    def test_none_name(self):
        with self.assertRaises(ValueError):
            get_price(None)


class CalculateOrderTotalTestCase(unittest.TestCase):
    def test_three_lattes(self):
        self.assertEqual(calculate_order_total(3, 280), 840)

    def test_zero_quantity(self):
        # на сервере нулевое количество — это сумма 0, не ошибка
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_zero_price(self):
        self.assertEqual(calculate_order_total(2, 0), 0)

    def test_price_times_quantity(self):
        self.assertAlmostEqual(calculate_order_total(3, 200), 600)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(1, -150)

    def test_drink_name_instead_of_quantity(self):
        # раньше тут получалась строка "latte" * 5
        with self.assertRaises(ValueError):
            calculate_order_total("latte", 5)

    def test_string_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, "280")

    def test_bool_quantity(self):
        with self.assertRaises(ValueError):
            calculate_order_total(True, 280)


class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_latte(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_price_is_really_max(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(price, max(MENU.values()))
        self.assertTrue(price > MENU["tea"])
        self.assertFalse(name == "espresso")

    def test_empty_menu(self):
        saved = MENU.copy()
        MENU.clear()
        try:
            with self.assertRaises(ValueError):
                get_most_expensive_drink()
        finally:
            MENU.update(saved)


class GenerateWifiPasswordTestCase(unittest.TestCase):
    def test_default_length_is_8(self):
        self.assertEqual(len(generate_wifi_password()), 8)

    def test_custom_length(self):
        self.assertEqual(len(generate_wifi_password(12)), 12)

    def test_has_upper_lower_and_digit(self):
        for _ in range(10):
            password = generate_wifi_password(10)
            self.assertTrue(any(c in string.ascii_uppercase for c in password))
            self.assertTrue(any(c in string.ascii_lowercase for c in password))
            self.assertTrue(any(c in string.digits for c in password))

    def test_only_letters_and_digits(self):
        password = generate_wifi_password(16)
        allowed = string.ascii_letters + string.digits
        self.assertTrue(all(c in allowed for c in password))
        self.assertFalse(any(c in string.punctuation for c in password))

    def test_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

    def test_zero_and_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(0)
        with self.assertRaises(ValueError):
            generate_wifi_password(-3)

    def test_bad_length_type(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("8")
        with self.assertRaises(ValueError):
            generate_wifi_password(8.5)


class FormatReceiptTestCase(unittest.TestCase):
    def test_latte_two_cups(self):
        receipt = format_receipt("latte", 2)
        self.assertRegex(
            receipt,
            r"Чек CampusCoffee\nНапиток: latte\nКоличество: 2\nИтого: 560 руб\.",
        )

    def test_zero_quantity(self):
        receipt = format_receipt("tea", 0)
        self.assertIn("Итого: 0 руб.", receipt)
        self.assertIn("Количество: 0", receipt)

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("margarita", 1)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_string_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("espresso", "2")


if __name__ == "__main__":
    unittest.main()
