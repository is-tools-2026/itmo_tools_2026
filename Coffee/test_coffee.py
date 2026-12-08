
import unittest
import string
from unittest.mock import patch

from coffee import (
    MENU,
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt
)


class CoffeeTestCase(unittest.TestCase):

    # 1. get_price

    def test_get_price(self):
        self.assertEqual(get_price("latte"), 280)
        self.assertEqual(get_price("espresso"), 150)

    def test_get_price_empty(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_get_price_unknown(self):
        with self.assertRaises(ValueError):
            get_price("pizza")

    def test_get_price_invalid_type(self):
        with self.assertRaises(ValueError):
            get_price(123)


    # 2. calculate_order_total

    def test_calculate_order_total(self):
        self.assertEqual(calculate_order_total(5, 280), 1400)
        self.assertEqual(calculate_order_total(0, 280), 0)

    def test_calculate_order_total_float(self):
        self.assertAlmostEqual(calculate_order_total(3, 0.1), 0.3)

    def test_calculate_order_total_negative(self):
        with self.assertRaises(ValueError):
            calculate_order_total(-1, 150)

        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_calculate_order_total_invalid_type(self):
        with self.assertRaises(ValueError):
            calculate_order_total("two", 150)

        with self.assertRaises(ValueError):
            calculate_order_total(2, "150")


    # 3. get_most_expensive_drink

    def test_get_most_expensive_drink(self):
        name, price = get_most_expensive_drink()

        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)
        self.assertTrue(price == max(MENU.values()))

    def test_get_most_expensive_drink_empty_menu(self):
        with patch.dict(MENU, {}, clear=True):
            with self.assertRaises(ValueError):
                get_most_expensive_drink()


    # 4. generate_wifi_password

    def test_generate_wifi_password(self):
        password = generate_wifi_password()

        self.assertEqual(len(password), 8)
        self.assertTrue(any(c.isupper() for c in password))
        self.assertTrue(any(c.islower() for c in password))
        self.assertTrue(any(c.isdigit() for c in password))

        self.assertFalse(
            any(c not in string.ascii_letters + string.digits
                for c in password)
        )

    def test_generate_wifi_password_custom_length(self):
        password = generate_wifi_password(12)
        self.assertEqual(len(password), 12)

    def test_generate_wifi_password_minimum_length(self):
        password = generate_wifi_password(8)
        self.assertEqual(len(password), 8)

    def test_generate_wifi_password_invalid_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(7)

        with self.assertRaises(ValueError):
            generate_wifi_password(0)

        with self.assertRaises(ValueError):
            generate_wifi_password(-1)

    def test_generate_wifi_password_invalid_type(self):
        with self.assertRaises(ValueError):
            generate_wifi_password("eight")

        with self.assertRaises(ValueError):
            generate_wifi_password(8.5)


    # 5. format_receipt

    def test_format_receipt(self):
        receipt = format_receipt("latte", 2)

        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertRegex(receipt, r"Итого: 560 руб\.")

    def test_format_receipt_zero_quantity(self):
        receipt = format_receipt("latte", 0)
        self.assertIn("Итого: 0 руб.", receipt)

    def test_format_receipt_empty_name(self):
        with self.assertRaises(ValueError):
            format_receipt("", 1)

    def test_format_receipt_unknown_drink(self):
        with self.assertRaises(ValueError):
            format_receipt("pizza", 1)

    def test_format_receipt_negative_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", -1)

    def test_format_receipt_invalid_quantity(self):
        with self.assertRaises(ValueError):
            format_receipt("latte", "two")

        with self.assertRaises(ValueError):
            format_receipt("latte", 1.5)

    def test_format_receipt_invalid_name(self):
        with self.assertRaises(ValueError):
            format_receipt(123, 1)


if __name__ == "__main__":
    unittest.main()
