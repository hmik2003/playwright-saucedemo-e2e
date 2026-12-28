# SauceDemo end-to-end tests with Playwright and Python

[![Tests](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/tests.yml/badge.svg)](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/tests.yml)
[![Results](https://img.shields.io/endpoint?url=https://hmik2003.github.io/playwright-saucedemo-e2e/badge.json)](https://hmik2003.github.io/playwright-saucedemo-e2e/)
![Playwright](https://img.shields.io/badge/Playwright-1.66-2EAD33?logo=playwright&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white)
[![License](https://img.shields.io/badge/license-MIT-blue)](LICENSE)

[SauceDemo](https://www.saucedemo.com) is a practice shop with several test users. Some of them see a broken version of the shop. These tests cover the healthy shop, and also find what is broken for the other users.

**[Open the latest report](https://hmik2003.github.io/playwright-saucedemo-e2e/)** · [See the runs](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/tests.yml)

## Bugs found

The same seven checks run for five users. This is what they found:

| Check | standard_user | performance_glitch_user | problem_user | error_user | visual_user |
| --- | :---: | :---: | :---: | :---: | :---: |
| Every product has its own picture | ✅ | ✅ | 🐞 | ✅ | 🐞 |
| The prices are right | ✅ | ✅ | ✅ | ✅ | 🐞 |
| A click opens the right product | ✅ | ✅ | 🐞 | ✅ | ✅ |
| The list can be sorted | ✅ | ✅ | 🐞 | 🐞 | ✅ |
| Every product can be added to the cart | ✅ | ✅ | 🐞 | 🐞 | ✅ |
| The last name can be typed | ✅ | ✅ | 🐞 | 🐞 | ✅ |
| An order can be finished | ✅ | ✅ | ✅ | 🐞 | ✅ |

The list of known bugs is in [test_other_users.py](tests/test_other_users.py). A new bug turns the run red, and so does a known bug that suddenly works, so the table and the code stay in step.

## What is tested

| File | What it checks |
| --- | --- |
| [test_login.py](tests/test_login.py) | Signing in and out, six refused sign-ins with their exact messages, five pages that need a signed-in user |
| [test_products.py](tests/test_products.py) | Every price, all four ways to sort, the detail page |
| [test_cart.py](tests/test_cart.py) | Adding, removing, the counter, a reload |
| [test_checkout.py](tests/test_checkout.py) | A full order, required fields, and the item total, 8% tax and total for one, three and all products |
| [test_other_users.py](tests/test_other_users.py) | The table above |

Every test runs on Chromium, Firefox, WebKit and a phone-sized screen.

## Run it

```bash
pip install -r requirements.txt
playwright install

pytest                       # Chromium
pytest -n 4                  # four tests at a time
pytest --browser firefox
pytest --device "Pixel 7"
pytest --headed --slowmo 500 # watch it
```

## How it is built

- **Tests check exact values.** The checkout test works out the tax itself and compares every amount. "The total is more than zero" would miss a wrong tax rate.
- **Tests start where they need to.** A cart test sets the sign-in cookie and fills the cart before the page opens. Only the login tests use the login form.
- **[Page objects](pages) hold locators and actions.** What should happen stays in the test.
- **Money is calculated with `Decimal`**, because `0.1 + 0.2` is not `0.3` with ordinary numbers.

SauceDemo is run by Sauce Labs for practice, and its users and password are on its login page. If the site is down, these tests are red too.
