# Playwright SauceDemo E2E (Python)

[![Playwright Tests](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/playwright.yml/badge.svg)](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/playwright.yml)
[![Tests](https://img.shields.io/badge/tests-17%20passing-brightgreen)](https://github.com/hmik2003/playwright-saucedemo-e2e)
[![Playwright](https://img.shields.io/badge/Playwright-Python-blue?logo=playwright)](https://playwright.dev/python/)
[![Python](https://img.shields.io/badge/Python-3.12-blue?logo=python)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Full end-to-end test suite for [SauceDemo](https://www.saucedemo.com/) using **Playwright for Python** with the **Page Object Model** pattern.

## Features

- **Python + pytest** — industry-standard test stack
- **Page Object Model** — maintainable, scalable architecture
- **Custom fixtures** — pre-authenticated sessions via `conftest.py`
- **GitHub Actions** — automated runs on every push
- **17 test cases** — login, cart, checkout, sorting

## Project Structure

```
playwright-saucedemo-e2e/
├── .github/workflows/
├── conftest.py          # pytest fixtures
├── fixtures/            # Test data
├── pages/               # Page Object classes
├── tests/               # pytest test modules
├── utils/               # Helper functions
├── pytest.ini
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python 3.11+
- pip

### Installation

```bash
git clone https://github.com/hmik2003/playwright-saucedemo-e2e.git
cd playwright-saucedemo-e2e
pip install -r requirements.txt
playwright install
```

### Run Tests

```bash
pytest --browser chromium
pytest --browser chromium --headed
pytest tests/test_login.py -v
```

## Test Coverage

| Suite    | Tests | Scenarios                                     |
|----------|-------|-----------------------------------------------|
| Login    | 5     | Valid login, locked user, invalid credentials |
| Cart     | 4     | Add, remove, multi-item, continue shopping    |
| Checkout | 4     | Full flow, validation, cancel, subtotal       |
| Sorting  | 4     | Name A-Z/Z-A, price low-high/high-low         |

## Tech Stack

- [Playwright for Python](https://playwright.dev/python/)
- [pytest](https://docs.pytest.org/)
- [pytest-playwright](https://github.com/microsoft/playwright-pytest)
- [GitHub Actions](https://github.com/features/actions)

## License

MIT
