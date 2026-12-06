"""
Unit-тесты для модуля вузовской кофейни «CampusCoffee».
"""

import unittest
import string

from coffee import (
    get_price,
    calculate_order_total,
    get_most_expensive_drink,
    generate_wifi_password,
    format_receipt,
    MENU
)   

# Пример
class GetPriceTestCase(unittest.TestCase):
    def test_espresso_price(self):
        self.assertEqual(get_price("espresso"), 150)

    def test_capuccino_price(self):
        self.assertEqual(get_price("capuccino"), 250)

    def test_unknown_drink(self):
        with self.assertRaises(ValueError):
            get_price("asd")

    def test_empty_name(self):
        with self.assertRaises(ValueError):
            get_price("")

    def test_non_string_name(self):
       with self.assertRaises(ValueError):
           get_price(5)

# generate_wifi_password Tests ========================================
class GenerateWifiPassword(unittest.TestCase):
    def test_default_length(self):
        password = generate_wifi_password(8)
        self.assertEqual(len(password), 8)
    
    def test_password_too_short(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(5)

    def test_password_too_long(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(14)
    
    def test_not_int(self):
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password("8")
    
    def test_none_length(self):
        with self.assertRaises((TypeError, ValueError)):
            generate_wifi_password(None)
    
    def test_negative_length(self):
        with self.assertRaises(ValueError):
            generate_wifi_password(-5)
            
    def test_contains_lowercase(self):
        self.assertTrue(any(c.islower() for c in generate_wifi_password(8)))

    def test_contains_uppercase(self):
        self.assertTrue(any(c.isupper() for c in generate_wifi_password(8)))

    def test_contains_int(self):
        self.assertTrue(any(c.isdigit() for c in generate_wifi_password(8)))
     
    def test_only_letters_and_int(self):
        pwd = generate_wifi_password(8)
        allowed = string.ascii_letters + string.digits
        self.assertTrue(all(c in allowed for c in pwd))   

# calculate_order_total Tests ========================================
class CalculateOrderTotal(unittest.TestCase):
    def test_deafult(self):
        menu_point = "espresso"
        self.assertEqual(calculate_order_total(menu_point, 2), 300)
        
    def test_menu_espresso(self):
        menu_point = "espresso"
        self.assertEqual(calculate_order_total(menu_point, 1), 150)
    
    def test_menu_cap(self):
        menu_point = "capuccino"
        self.assertEqual(calculate_order_total(menu_point, 1), 250)
    
    def test_menu_lat(self):
        menu_point = "latte"
        self.assertEqual(calculate_order_total(menu_point, 1), 280)
    
    def test_menu_amer(self):
        menu_point = "americano"
        self.assertEqual(calculate_order_total(menu_point, 1), 200)
    
    def test_menu_tea(self):
        menu_point = "tea"
        self.assertEqual(calculate_order_total(menu_point, 1), 120)
    
    def test_menu_hot_choco(self):
        menu_point = "hot_chocolate"
        self.assertEqual(calculate_order_total(menu_point, 1), 220)
    
    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            menu_point = "tea"
            calculate_order_total(menu_point, -1)

    def test_negative_price(self):
        with self.assertRaises(ValueError):
            calculate_order_total(2, -150)

    def test_both_negative(self):
        menu_point = MENU["tea"]
        with self.assertRaises(ValueError):
            menu_point = "tea"
            calculate_order_total(menu_point, -1)

    def test_wrong_item(self):
        with self.assertRaises((TypeError, ValueError)):
            calculate_order_total("frappe", 1)

    def test_string_price(self):
        with self.assertRaises((TypeError, ValueError)):
            menu_point = "tea"
            calculate_order_total(menu_point, "150")

    def test_none_quantity(self):
        with self.assertRaises((TypeError, ValueError)):
            menu_point = "tea"
            calculate_order_total(None, 1)

    def test_none_price(self):
        with self.assertRaises((TypeError, ValueError)):
            menu_point = "tea"
            calculate_order_total(menu_point, None)
    
    def test_none_price(self):
        with self.assertRaises((TypeError, ValueError)):
            menu_point = 1
            calculate_order_total(menu_point, None)
            
# get_most_expensive_drink tests ==============================================
class GetMostExpensiveDrinkTestCase(unittest.TestCase):
    def test_deafult_max(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(name, "latte")
        self.assertEqual(price, 280)

    def test_returns_tuple(self):
        result = get_most_expensive_drink()
        self.assertIsInstance(result, tuple)
        self.assertEqual(len(result), 2)

    def test_product_in_menu(self):
        name, price = get_most_expensive_drink()
        self.assertEqual(price, MENU[name])

    def test_price_is_max(self):
        _, price = get_most_expensive_drink()
        for name, menu_price in MENU.items():
            with self.subTest(drink = name):
                self.assertGreaterEqual(price, menu_price)

    def test_name_is_string(self):
        name, _ = get_most_expensive_drink()
        self.assertIsInstance(name, str)
    
# format_receipt tests ==============================================
class FormatReceiptTestCase(unittest.TestCase):
    def test_single_drink(self):
        receipt = format_receipt(["latte"], [2])
        self.assertIn("Напиток: latte", receipt)
        self.assertIn("Количество: 2", receipt)
        self.assertIn("Итого: 560 руб.", receipt)

    def test_multiple_drinks(self):
        receipt = format_receipt(["latte", "espresso", "tea"], [2, 1, 3])
        self.assertIn("Напиток: latte, espresso, tea", receipt)
        self.assertIn("Количество: 2, 1, 3", receipt)
        self.assertIn("Итого: 1070 руб.", receipt)  

    def test_header(self):
        receipt = format_receipt(["espresso"], [1])
        self.assertTrue(receipt.startswith("\n=== Чек CampusCoffee ===\n"))

    def test_total_label(self):
        receipt = format_receipt(["tea"], [3])
        self.assertIn("Итого: 360 руб.", receipt)

    def test_names_not_list(self):
        with self.assertRaises(TypeError):
            format_receipt("latte", [1])

    def test_quantities_not_list(self):
        with self.assertRaises(TypeError):
            format_receipt(["latte"], 1)

    def test_empty_lists(self):
        with self.assertRaises(ValueError):
            format_receipt([None], [None])

    def test_length_mismatch(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte", "tea"], [1])

    def test_unknown_drink_in_list(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte", "asd"], [1, 1])

    def test_empty_name_in_list(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte", ""], [1, 1])

    def test_non_string_name_in_list(self):
        with self.assertRaises(TypeError):
            format_receipt(["latte", 5], [1, 1])

    def test_negative_quantity_in_list(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte"], [-1])

    def test_zero_quantity_in_list(self):
        with self.assertRaises(ValueError):
            format_receipt(["latte"], [0])

    def test_string_quantity_in_list(self):
        with self.assertRaises(TypeError):
            format_receipt(["latte"], ["2"])

if __name__ == "__main__":
    unittest.main()