"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import string
import unittest
from unittest import mock
from unittest.mock import patch


from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt
)

class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("unknown_drink")

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            get_price(5)

    def test_empty_name(self):
       with self.assertRaises(ValueError):
           get_price("")


class CalculateOrderTotalTestCase(unittest.TestCase):
  def test_get_order_total(self):
     self.assertEqual(calculate_order_total(2, 250), 500)

  def test_negative_params(self):
    with self.assertRaises(ValueError):
      calculate_order_total(-1, 5)

  def test_quantity_zero(self):
    with self.assertRaises(ValueError):
      calculate_order_total(0, 250)

  def test_price_zero(self):
    with self.assertRaises(ValueError):
      calculate_order_total(2, 0)

  def test_wrong_type(self):
    with self.assertRaises(ValueError):
      calculate_order_total(2.1, 0)

  def test_order_total_almost_equal(self):
    total = calculate_order_total(3, 280)
    self.assertAlmostEqual(total / 3, 280.0, places=2)

  def test_string_params(self):
     with self.assertRaises(ValueError):
        calculate_order_total('2', 1)


class GenerateWifiPasswordTestCase(unittest.TestCase):
  def test_default_length(self):
    password = generate_wifi_password()
    self.assertEqual(len(password), 8)

  def test_custom_length(self):
    password = generate_wifi_password(12)
    self.assertEqual(len(password), 12)

  def test_valid_password_content(self):
    allowed = string.ascii_letters + string.digits
    password = generate_wifi_password(10)

    self.assertTrue(any(c.isupper() for c in password))
    self.assertTrue(any(c.islower() for c in password))
    self.assertTrue(any(c.isdigit() for c in password))
    self.assertTrue(all(c in allowed for c in password))
    self.assertFalse(any(c in string.whitespace for c in password))
    self.assertFalse(any(c in string.punctuation for c in password))

  def test_length_less_than_8(self):
    with self.assertRaises(ValueError):
      generate_wifi_password(7)

  def test_zero_ascii_lowercase(self):
    with patch(
        "coffee.random.choice",
          side_effect=["A", "B", "1", "A", "B", "1", "A", "B"],
          ):
        with self.assertRaises(ValueError):
            generate_wifi_password(8)

  def test_zero_ascii_uppercase(self):
    with patch(
        "coffee.random.choice",
        side_effect=["a", "b", "1", "a", "b", "1", "a", "b"],
    ):
      with self.assertRaises(ValueError):
        generate_wifi_password(8)

  def test_zero_digits(self):
    with patch(
        "coffee.random.choice",
        side_effect=["a", "b", "A", "a", "b", "B", "a", "b"],
    ):
      with self.assertRaises(ValueError):
        generate_wifi_password(8)

class GetMostExpensiveDrinkTestCase(unittest.TestCase):
  def test_is_tuple(self):
    self.assertIsInstance(get_most_expensive_drink(), tuple)

  def test_most_expensive_drink_value(self):
    self.assertEqual(get_most_expensive_drink(), ("latte", 280))

  def test_empty_menu(self):
    with patch.dict("coffee.MENU", {}, clear=True):
       with self.assertRaises(ValueError):
          get_most_expensive_drink()

class FormatReceiptTestCase(unittest.TestCase):
  def test_valid_receipt(self):
    p = (
        r"^\n---Чек Coffee---\n"
        r"Напиток: latte\n"
        r"Количество: 1\n"
        r"Итого: 280 руб\.\n$"
    )
    self.assertRegex(format_receipt("latte", 1), p)

  def test_empty_drink_name(self):
    with self.assertRaises(ValueError):
       format_receipt("", 2)

  def test_unknown_drink(self):
    with self.assertRaises(ValueError):
      format_receipt("milk", 2)

  def test_negative_quantity(self):
    with self.assertRaises(ValueError):
        format_receipt("latte", -1)

if __name__ == "__main__":
    unittest.main()
