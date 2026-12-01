# Отчёт по лабораторной работе №4  
## «Побудь тестировщиком»

**Университет:** ИТМО  
**Дисциплина:** ИСРПО  
**Выполнил:** Хабибуллин Раян  
**ИСУ:** 561138  
**Ветка:** `test_561138`  
**Репозиторий:** [is-tools-2026/itmo_tools_2026](https://github.com/is-tools-2026/itmo_tools_2026)  
**Дата:** 1 декабря 2026 г.

---

## 1. Цели и задачи тестирования

Цель работы — проверить модуль вузовской кофейни CampusCoffee как QA-инженер: не полагаться на заявления разработчиков, а подтвердить поведение автоматическими тестами.

**Задачи:**

- изучить функции `Coffee/coffee.py` и REST-обёртку `Coffee/server-coffee/server.py`;
- составить позитивные, негативные и граничные сценарии;
- написать unit-тесты на `unittest.TestCase`;
- найти дефекты (нет проверок типов, отрицательные значения, неверный формат чека, `print` при импорте);
- исправить код, добавить обработку ошибок и функцию скидки;
- покрыть HTTP-эндпоинты тестами Flask и коллекцией Bruno;
- зафиксировать результаты до и после исправлений.

**Критерий успеха:** все тесты `test_coffe.py` и `test_server.py` проходят; на каждую функцию есть позитивные и негативные проверки.

---

## 2. Описание тестируемого продукта

Продукт — бэкенд-логика кофейни CampusCoffee.

**Меню (название → цена, руб.):**

| Напиток         | Цена |
|-----------------|------|
| espresso        | 150  |
| capuccino       | 250  |
| latte           | 280  |
| americano       | 200  |
| tea             | 120  |
| hot_chocolate   | 220  |

**Скидки:** `STUDENT10` (10 %), `TEACHER15` (15 %), `HAPPY_HOUR` (20 %), `FIRST_ORDER` (5 %).

**Функции модуля:**

| Функция | Назначение |
|---------|------------|
| `get_price(drink_name)` | цена по названию |
| `calculate_order_total(quantity, price)` | сумма заказа |
| `get_most_expensive_drink()` | самый дорогой напиток |
| `generate_wifi_password(length=8)` | пароль Wi-Fi (латиница и цифры, минимум одна заглавная, одна строчная, одна цифра) |
| `format_receipt(drink_name, quantity)` | текстовый чек |
| `apply_discount(total, discount_code)` | применение промокода (добавлена, потому что `DISCOUNTS` не использовался) |

**REST API (Flask, порт 5000):**

- `POST /api/order-total`
- `GET /api/most-expensive`
- `GET /api/wifi-password`
- `POST /api/receipt`

---

## 3. Область тестирования

**В области:** все публичные функции `coffee.py` и четыре HTTP-эндпоинта.

Проверялись:

- корректные заказы;
- границы: ноль, отрицательные числа, пустые строки, `None`, большие числа, дробные цены, `bool`;
- несуществующие напитки и промокоды;
- формат чека;
- свойства пароля Wi-Fi.

**Вне области:** нагрузка, UI, оплата, аутентификация, безопасность инфраструктуры.

---

## 4. Стратегия тестирования

1. Анализ кода и контрактов в docstring.
2. Модульные тесты `unittest.TestCase` с разными `assertX`: `assertEqual`, `assertTrue`, `assertFalse`, `assertRaises`, `assertRaisesRegex`, `assertAlmostEqual`, `assertIsInstance`, `assertIn`, `assertRegex`.
3. Тесты API через `Flask.test_client`.
4. Коллекция Bruno (файлы `.bru` в Git) для повторяемого прогона HTTP.

Техники: классы эквивалентности, граничные значения, негативные входы (типы и домен), проверка текста исключений.

---

## 5. Критерии приёмки

Тестирование завершено, если:

- на каждую функцию модуля не меньше трёх тестов;
- есть позитив, негатив, проверки типов и границ;
- неверные данные дают `TypeError` или `ValueError`, а не «тихий» неверный результат;
- чек соответствует формату: `Чек CampusCoffee`, строки «Напиток», «Количество», «Итого»;
- `python -m unittest test_coffe.py -v` завершается без ошибок.

---

## 6. Ожидаемые результаты

- протокол дефектов;
- зелёный прогон unit-тестов после правок;
- коллекция Bruno;
- отчёт с метриками (число тестов, число дефектов).

Исходники тестов — в репозитории, ветка `test_561138`.

---

## 7. Найденные баги

До исправлений модуль вёл себя небезопасно.

| Функция / место | Дефект | Последствия |
|-----------------|--------|-------------|
| `calculate_order_total` | Нет проверки типов и знака. Вызов `('latte', 5)` возвращает строку из пяти названий | Неверная сумма, порча чека и API |
| `calculate_order_total` | Отрицательные `quantity` / `price` принимаются | Отрицательная «выручка» |
| `get_price` | Нестроковое имя даёт неясный `TypeError` от словаря | Нельзя отличить «нет в меню» от «неверный тип» |
| `get_most_expensive_drink` | Пустое меню не обработано | Непонятная ошибка `max()` |
| `generate_wifi_password` | Нет проверки типа `length` (`None`, строка, float) | `TypeError` без контракта |
| `format_receipt` | Заголовок `---Чек Coffee---` вместо `Чек CampusCoffee`; нет проверки типа `quantity` | Чек не по спецификации |
| модуль | `print(...)` при импорте | Побочные эффекты в тестах |
| `DISCOUNTS` | Словарь нигде не использовался | Нет логики скидок |
| `POST /api/order-total` | Исключения из `calculate_order_total` не ловились | HTTP 500 вместо 400 |

---

## 8. Исправления

В `coffee.py`:

- для чисел проверка `type(x) is int` / `type(x) in (int, float)`, чтобы отсечь `bool`;
- `get_price` — `TypeError` на не-строку, `ValueError` на неизвестное имя;
- `calculate_order_total` — типы и неотрицательность;
- `get_most_expensive_drink` — `ValueError` при пустом меню;
- `generate_wifi_password` — тип и минимум длины 8;
- `format_receipt` — типы, пустое имя, отсутствие в меню, отрицательное количество; заголовок по спецификации;
- добавлена `apply_discount`;
- демонстрационные `print` удалены.

В `server.py` исключения `TypeError` / `ValueError` из бизнес-логики превращаются в HTTP 400 с полем `error`.

---

## 9. Повторный запуск тестов

### 9.1. Unit-тесты модуля кофейни

**Команда** (из каталога `Coffee`):

```bash
python -m unittest test_coffe.py -v
```

**Фактический результат** (1 декабря 2026 г., Python 3.14, venv):

```
test_all_codes_exist (test_coffe.ApplyDiscountTestCase.test_all_codes_exist) ... ok
test_bool_total (test_coffe.ApplyDiscountTestCase.test_bool_total) ... ok
test_empty_code (test_coffe.ApplyDiscountTestCase.test_empty_code) ... ok
test_first_order (test_coffe.ApplyDiscountTestCase.test_first_order) ... ok
test_happy_hour (test_coffe.ApplyDiscountTestCase.test_happy_hour) ... ok
test_negative_total (test_coffe.ApplyDiscountTestCase.test_negative_total) ... ok
test_none_code (test_coffe.ApplyDiscountTestCase.test_none_code) ... ok
test_none_total (test_coffe.ApplyDiscountTestCase.test_none_total) ... ok
test_result_is_number (test_coffe.ApplyDiscountTestCase.test_result_is_number) ... ok
test_string_total (test_coffe.ApplyDiscountTestCase.test_string_total) ... ok
test_student_discount (test_coffe.ApplyDiscountTestCase.test_student_discount) ... ok
test_teacher_discount (test_coffe.ApplyDiscountTestCase.test_teacher_discount) ... ok
test_unknown_code (test_coffe.ApplyDiscountTestCase.test_unknown_code) ... ok
test_zero_total (test_coffe.ApplyDiscountTestCase.test_zero_total) ... ok
test_basic (test_coffe.CalculateOrderTotalTestCase.test_basic) ... ok
test_bool_quantity (test_coffe.CalculateOrderTotalTestCase.test_bool_quantity) ... ok
test_drink_name_instead_of_number (test_coffe.CalculateOrderTotalTestCase.test_drink_name_instead_of_number) ... ok
test_float_price (test_coffe.CalculateOrderTotalTestCase.test_float_price) ... ok
test_float_quantity (test_coffe.CalculateOrderTotalTestCase.test_float_quantity) ... ok
test_large_quantity (test_coffe.CalculateOrderTotalTestCase.test_large_quantity) ... ok
test_negative_price (test_coffe.CalculateOrderTotalTestCase.test_negative_price) ... ok
test_negative_quantity (test_coffe.CalculateOrderTotalTestCase.test_negative_quantity) ... ok
test_none_price (test_coffe.CalculateOrderTotalTestCase.test_none_price) ... ok
test_none_quantity (test_coffe.CalculateOrderTotalTestCase.test_none_quantity) ... ok
test_one_drink (test_coffe.CalculateOrderTotalTestCase.test_one_drink) ... ok
test_result_is_int (test_coffe.CalculateOrderTotalTestCase.test_result_is_int) ... ok
test_string_price (test_coffe.CalculateOrderTotalTestCase.test_string_price) ... ok
test_string_quantity (test_coffe.CalculateOrderTotalTestCase.test_string_quantity) ... ok
test_zero_price (test_coffe.CalculateOrderTotalTestCase.test_zero_price) ... ok
test_zero_quantity (test_coffe.CalculateOrderTotalTestCase.test_zero_quantity) ... ok
test_bool_quantity (test_coffe.FormatReceiptTestCase.test_bool_quantity) ... ok
test_empty_name (test_coffe.FormatReceiptTestCase.test_empty_name) ... ok
test_float_quantity (test_coffe.FormatReceiptTestCase.test_float_quantity) ... ok
test_negative_quantity (test_coffe.FormatReceiptTestCase.test_negative_quantity) ... ok
test_non_string_name (test_coffe.FormatReceiptTestCase.test_non_string_name) ... ok
test_none_name (test_coffe.FormatReceiptTestCase.test_none_name) ... ok
test_none_quantity (test_coffe.FormatReceiptTestCase.test_none_quantity) ... ok
test_receipt_contains_data (test_coffe.FormatReceiptTestCase.test_receipt_contains_data) ... ok
test_receipt_format_regex (test_coffe.FormatReceiptTestCase.test_receipt_format_regex) ... ok
test_receipt_header (test_coffe.FormatReceiptTestCase.test_receipt_header) ... ok
test_receipt_is_string (test_coffe.FormatReceiptTestCase.test_receipt_is_string) ... ok
test_receipt_lines_order (test_coffe.FormatReceiptTestCase.test_receipt_lines_order) ... ok
test_receipt_total_espresso (test_coffe.FormatReceiptTestCase.test_receipt_total_espresso) ... ok
test_string_quantity (test_coffe.FormatReceiptTestCase.test_string_quantity) ... ok
test_unhashable_name (test_coffe.FormatReceiptTestCase.test_unhashable_name) ... ok
test_unknown_drink (test_coffe.FormatReceiptTestCase.test_unknown_drink) ... ok
test_zero_quantity (test_coffe.FormatReceiptTestCase.test_zero_quantity) ... ok
test_custom_length (test_coffe.GenerateWifiPasswordTestCase.test_custom_length) ... ok
test_default_length (test_coffe.GenerateWifiPasswordTestCase.test_default_length) ... ok
test_float_length (test_coffe.GenerateWifiPasswordTestCase.test_float_length) ... ok
test_has_digit (test_coffe.GenerateWifiPasswordTestCase.test_has_digit) ... ok
test_has_lowercase (test_coffe.GenerateWifiPasswordTestCase.test_has_lowercase) ... ok
test_has_uppercase (test_coffe.GenerateWifiPasswordTestCase.test_has_uppercase) ... ok
test_length_below_minimum (test_coffe.GenerateWifiPasswordTestCase.test_length_below_minimum) ... ok
test_negative_length (test_coffe.GenerateWifiPasswordTestCase.test_negative_length) ... ok
test_none_length (test_coffe.GenerateWifiPasswordTestCase.test_none_length) ... ok
test_only_latin_letters_and_digits (test_coffe.GenerateWifiPasswordTestCase.test_only_latin_letters_and_digits) ... ok
test_passwords_are_random (test_coffe.GenerateWifiPasswordTestCase.test_passwords_are_random) ... ok
test_returns_string (test_coffe.GenerateWifiPasswordTestCase.test_returns_string) ... ok
test_string_length (test_coffe.GenerateWifiPasswordTestCase.test_string_length) ... ok
test_zero_length (test_coffe.GenerateWifiPasswordTestCase.test_zero_length) ... ok
test_empty_menu (test_coffe.GetMostExpensiveDrinkTestCase.test_empty_menu) ... ok
test_name_and_price (test_coffe.GetMostExpensiveDrinkTestCase.test_name_and_price) ... ok
test_not_the_cheapest (test_coffe.GetMostExpensiveDrinkTestCase.test_not_the_cheapest) ... ok
test_price_is_maximum (test_coffe.GetMostExpensiveDrinkTestCase.test_price_is_maximum) ... ok
test_price_matches_menu (test_coffe.GetMostExpensiveDrinkTestCase.test_price_matches_menu) ... ok
test_returns_tuple_of_two (test_coffe.GetMostExpensiveDrinkTestCase.test_returns_tuple_of_two) ... ok
test_uses_current_menu (test_coffe.GetMostExpensiveDrinkTestCase.test_uses_current_menu) ... ok
test_all_menu_items (test_coffe.GetPriceTestCase.test_all_menu_items) ... ok
test_capuccino_price (test_coffe.GetPriceTestCase.test_capuccino_price) ... ok
test_empty_name (test_coffe.GetPriceTestCase.test_empty_name) ... ok
test_espresso_price (test_coffe.GetPriceTestCase.test_espresso_price) ... ok
test_name_with_spaces (test_coffe.GetPriceTestCase.test_name_with_spaces) ... ok
test_non_string_name (test_coffe.GetPriceTestCase.test_non_string_name) ... ok
test_none_name (test_coffe.GetPriceTestCase.test_none_name) ... ok
test_price_is_int (test_coffe.GetPriceTestCase.test_price_is_int) ... ok
test_prices_are_positive (test_coffe.GetPriceTestCase.test_prices_are_positive) ... ok
test_unhashable_name (test_coffe.GetPriceTestCase.test_unhashable_name) ... ok
test_unicode_name (test_coffe.GetPriceTestCase.test_unicode_name) ... ok
test_unknown_drink (test_coffe.GetPriceTestCase.test_unknown_drink) ... ok
test_wrong_case (test_coffe.GetPriceTestCase.test_wrong_case) ... ok

----------------------------------------------------------------------
Ran 81 tests in 0.004s

OK
```

**Итог:** 81 тест, 0 падений, 0 ошибок.

Покрытие по классам тестов:

| Класс | Что проверяет | Результат |
|-------|----------------|-----------|
| `GetPriceTestCase` | цена, неизвестный напиток, пустая строка, типы, регистр, юникод | все ok |
| `CalculateOrderTotalTestCase` | сумма, ноль, отрицательные, float, `bool`, строки | все ok |
| `GetMostExpensiveDrinkTestCase` | `latte` / 280, пустое меню, подмена MENU | все ok |
| `GenerateWifiPasswordTestCase` | длина, состав, короткая длина, неверный тип | все ok |
| `FormatReceiptTestCase` | формат чека (regex + подстроки), границы, типы | все ok |
| `ApplyDiscountTestCase` | все промокоды, ноль, неизвестный код, типы | все ok |

### 9.2. Тесты сервера

```bash
cd Coffee/server-coffee
python -m unittest test_server.py -v
```

Результат: **16 тестов, OK** (HTTP 200 на валидных запросах, 400 на невалидных: отрицательное количество, неизвестный напиток, короткий пароль Wi-Fi).

### 9.3. Bruno

Коллекция: `Coffee/server-coffee/bruno/coffee-api/`.

Окружение `local`: `baseUrl = http://localhost:5000`.

Запросы: стоимость заказа, самый дорогой напиток, пароль Wi-Fi (успех и слишком короткая длина), чек (успех и неизвестный напиток).

Запуск сервера:

```bash
cd Coffee/server-coffee
pip install -r requirements.txt
python server.py
```

---

## 10. Выводы

Тестирование показало, что код, который «работает на счастливом пути», ломается на неверных типах и отрицательных числах: Python молча умножает строку на число (`'latte' * 5`), а API мог отдать 500. Явные исключения и unit-тесты закрывают эти дыры до релиза.

**Что сделано по работе в целом:**

1. Изучен модуль кофейни, написаны unit-тесты на все функции.
2. Найдены и исправлены баги, добавлена обработка ошибок.
3. Дописана `apply_discount` для справочника скидок.
4. Обновлены тесты и обработка ошибок REST API.
5. Добавлена коллекция Bruno.
6. Результаты повторного прогона: **81/81 OK** для `test_coffe.py`.

**Освоенные навыки:** `unittest`, граничные значения, проверка чека регулярным выражением, Flask-клиент, Bruno в Git, план тестирования из 10 пунктов.

Code review коллеги — построчные комментарии в GitHub Pull Request после публикации ветки `test_561138`.
