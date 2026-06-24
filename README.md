# Playwright SauceDemo E2E

[![Playwright Tests](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/playwright.yml/badge.svg)](https://github.com/hmik2003/playwright-saucedemo-e2e/actions/workflows/playwright.yml)
[![Tests](https://img.shields.io/badge/tests-17%20passing-brightgreen)](https://github.com/hmik2003/playwright-saucedemo-e2e)
[![Playwright](https://img.shields.io/badge/Playwright-1.49-blue?logo=playwright)](https://playwright.dev)
[![TypeScript](https://img.shields.io/badge/TypeScript-5.7-blue?logo=typescript)](https://www.typescriptlang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Full end-to-end test suite for [SauceDemo](https://www.saucedemo.com/) — a purpose-built e-commerce demo site. Covers login flows, shopping cart, checkout, and product sorting using the **Page Object Model** pattern.

> **Portfolio highlight:** Demonstrates classic QA scenarios recruiters expect — structured POM, reusable fixtures, and CI-ready Playwright setup.

## Features

- **Page Object Model** — maintainable, scalable test architecture
- **Custom fixtures** — pre-authenticated sessions for faster test setup
- **Multi-browser** — Chromium and Firefox in CI
- **GitHub Actions** — automated test runs on every push
- **17 test cases** covering login, cart, checkout, and sorting

## Project Structure

```
playwright-saucedemo-e2e/
├── .github/workflows/     # CI pipeline
├── fixtures/              # Test data & Playwright fixtures
├── pages/                 # Page Object classes
├── tests/                 # Test specifications
├── utils/                 # Helper functions
├── playwright.config.ts
└── package.json
```

## Getting Started

### Prerequisites

- [Node.js](https://nodejs.org/) 18+
- npm 9+

### Installation

```bash
git clone https://github.com/hmik2003/playwright-saucedemo-e2e.git
cd playwright-saucedemo-e2e
npm install
npx playwright install
```

### Run Tests

```bash
# Headless (default)
npm test

# Headed mode
npm run test:headed

# Interactive UI mode
npm run test:ui

# Debug mode
npm run test:debug
```

### View Report

```bash
npm run report
```

## Test Coverage

| Suite     | Tests | Scenarios                                      |
|-----------|-------|------------------------------------------------|
| Login     | 5     | Valid login, locked user, invalid credentials  |
| Cart      | 4     | Add, remove, multi-item, continue shopping     |
| Checkout  | 4     | Full flow, validation, cancel, subtotal        |
| Sorting   | 4     | Name A-Z/Z-A, price low-high/high-low          |

## Tech Stack

- [Playwright](https://playwright.dev/) — browser automation
- [TypeScript](https://www.typescriptlang.org/) — type-safe tests
- [GitHub Actions](https://github.com/features/actions) — CI/CD

## License

MIT
