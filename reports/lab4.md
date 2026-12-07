# lab 4: testing the coffee module

isu: 458391. branch: `test_458391`. course base: `ec6978ac901ce659dbd8d04237787709f58de579`.

## 1. goals and tasks

test each coffee function, reproduce invalid-input bugs, keep tests in a separate first commit, fix defects, and repeat the checks. exchange the resulting pull request with a classmate for inline review.

## 2. product

`Coffee/coffee.py` stores a six-drink menu and exposes price lookup, order total, maximum price, wifi password generation, and receipt formatting. the flask server exposes four http endpoints. the module has no third-party dependencies; the server uses `server-coffee/requirements.txt`.

## 3. scope

| function | checks |
| --- | --- |
| `get_price` | all six known prices, output type, unknown and empty names, unicode names, number, None and list |
| `calculate_order_total` | ordinary and large orders, zero values, fractional price, negative values, strings, bool, None, NaN, infinity and float overflow |
| `get_most_expensive_drink` | normal menu, one item, tied maximum, empty menu and no mutation |
| `generate_wifi_password` | default and custom length, ascii alphabet, all three character classes, too-short, negative and invalid length types |
| `format_receipt` | exact existing format, total, zero quantity, unknown/empty names, negative quantity and invalid types |
| import | no demonstration output on import |
| server | all existing endpoint checks plus negative values, fractional/bool input, integer strings, non-object/malformed json, invalid wifi lengths, invalid receipt input and zero receipt |

## 4. strategy

use `unittest.TestCase` and different assertions: assertEqual, assertAlmostEqual, assertTrue, assertFalse, assertRaises, assertRaisesRegex and regex checks. expected totals and receipts are calculated independently. `patch.dict` restores the menu after temporary changes. random passwords are checked by properties rather than exact values. no existing server test was weakened. the duplicate original `test_empty_name` method was replaced with distinct tests so both cases run.

manual expectations used to design the tests: espresso costs 150; three espresso drinks cost 450; zero drinks cost 0; latte is the maximum at 280; two lattes give a receipt total of 560. the existing receipt header `---Чек Coffee---` is kept for compatibility with the server; the inherited docstring still names CampusCoffee.

## 5. acceptance criteria

all five functions have positive, negative and boundary checks. zero quantity and zero price are valid. quantity and password length must be integers excluding bool. module prices may be finite nonnegative int or float; the original server integer-price contract is retained. invalid types produce TypeError, invalid values produce ValueError. the server reports invalid requests as json with status 400. integer strings stay accepted by the http interface; fractional numeric values are rejected rather than truncated.

## 6. expected results

a test commit before fixes, reproducible before/after logs, corrected code, and a pull request ready for peer review. no coverage percentage or manual browser result is claimed.

## 7. reproduced defects

- negative order values produced a negative total; strings could repeat instead of multiplying numbers.
- bool, fractional quantities, NaN and infinite prices were accepted.
- converting an enormous integer during floating-point multiplication raised an unhandled OverflowError.
- a list drink name caused TypeError from dictionary lookup rather than a useful domain error.
- empty menu raised the raw max() error. the selected contract now provides a clear menu error.
- invalid password length types failed inconsistently.
- receipts accepted fractional and boolean quantities.
- importing the module printed demonstrations and a random password.
- http conversion silently truncated fractional values and bool before validation. non-object json could raise AttributeError in the receipt endpoint. invalid wifi length strings silently fell back to the default.

## 8. fixes

added straightforward input checks, reused price lookup and order validation in the receipt, handled empty menus and float overflow, and put demonstrations behind the main guard. the maximum-price algorithm and password character construction were already correct and are retained. the http layer validates integer arguments and json shape, catches calculation errors, and rejects invalid query values. pre-existing comments and docstrings were preserved; no new comments or docstrings were introduced.

## 9. actual test runs

local environment: linux, python 3.14.4. server dependencies installed in a separate virtual environment.

| suite | run | passed | failures | errors | skipped |
| --- | ---: | ---: | ---: | ---: | ---: |
| module before fixes | 54 | 36 | 14 | 4 | 0 |
| module after fixes | 54 | 54 | 0 | 0 | 0 |
| server after fixes | 23 | 23 | 0 | 0 | 0 |

[before](evidence/lab4-before.txt) · [after](evidence/lab4-after.txt) · [server](evidence/lab4-server.txt)

```sh
cd Coffee
python -m unittest -v test_coffe.py
cd server-coffee
python -m pip install -r requirements.txt
python -m unittest -v test_server.py
```

tests first appeared in commit `73da2f0`. fixes and the report follow in a separate commit. remote ubuntu/windows verification belongs to lab 5.

## 10. conclusions and peer review

boundary tests exposed incorrect calculations and accidental python coercion. module tests isolate business rules, while server tests verify status codes and json handling. submitted [pull request #210](https://github.com/is-tools-2026/itmo_tools_2026/pull/210) and published a COMMENT [review of classmate pull request #206](https://github.com/is-tools-2026/itmo_tools_2026/pull/206#pullrequestreview-6226708980) from lowen-tokyo. the review contains three inline comments: two reproduced server issues and one optional tie-coverage suggestion. the reviewed head was `c497106ce1e75e886a8f5bfba23dda9690320d00` and was checked again before submission.

both supplied classmate suites passed: 26 module tests and 16 server tests, with zero failures, errors or skips. a separate temporary clone was mounted read-only in a network-isolated environment without personal files or credentials; server requirements were installed in a separate venv. the extra probes reproduce negative fractional values being coerced to zero, bool to one, OverflowError for a large numeric exponent, and a 500 response for non-object receipt json. invalid wifi length strings fall back to 8, which needs an explicit api contract. the review identifies pre-existing server behavior separately from the changed code.

[classmate module run](evidence/ivan-module-tests.txt) · [classmate server run](evidence/ivan-server-tests.txt) · [additional probes](evidence/ivan-extra-checks.txt)

no classmate source or tests were edited or pushed. the classmate has not yet reviewed this branch, so no peer approval is claimed. both pull requests remain open.
