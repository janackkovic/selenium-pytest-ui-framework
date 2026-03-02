# Selenium PyTest UI Automation Framework

A scalable UI automation framework built with Selenium and PyTest.

This project demonstrates a structured test automation architecture using:
- Page Object Model (POM)
- BasePage abstraction layer
- Centralized logging
- Screenshot on failure
- Headless browser execution
- Parallel test execution (pytest-xdist)
- GitHub Actions CI integration
- Environment-based configuration (.env)

---

## 🔧 Tech Stack

- Python 3.14
- Selenium
- PyTest
- pytest-xdist
- WebDriver Manager
- python-dotenv
- GitHub Actions

---

## 📁 Project Structure

## 📁 Project Structure

```text
selenium-pytest-ui-framework/
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── inventory_page.py
│
├── tests/
│   └── test_login.py
│
├── utils/
│   └── logger.py
│
├── screenshots/
├── logs/
│
├── conftest.py
├── config.py
├── pytest.ini
├── requirements.txt
└── .env
```

---

## 🧠 Architecture Overview

The framework follows the Page Object Model design pattern.

- Each page is represented as a class.
- UI elements are defined as locators.
- User interactions are encapsulated as methods.
- Test logic is separated from UI implementation.

A BasePage layer centralizes:
- Element interactions
- Explicit waits
- Logging

This ensures maintainability and reduces code duplication.

```text
┌──────────────────────┐
│      Test Layer      │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│     Page Objects     │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│      BasePage        │
└──────────┬───────────┘
           ↓
┌──────────────────────┐
│   Selenium Driver    │
└──────────────────────┘
```

---

## 🚀 Running Tests

### Run all tests

```bash
pytest
```

Run only smoke tests
```bash
pytest -m smoke
```

Run in parallel
```bash
pytest -n 2
```

⚙️ Configuration 

Environment variables are controlled via .env file:

BASE_URL=https://www.saucedemo.com/
HEADLESS=true

Headless mode can be toggled without changing test code.

📸 Debugging Features

Automatic screenshot on test failure
Execution logs stored in logs/test_execution.log

🔄 CI Integration

Tests are automatically executed on every push and pull request via GitHub Actions.

---

## 🎯 Project Context

This project was built as a transition exercise from embedded/automotive testing into web-based UI automation.

With prior experience in:
- Hardware-in-the-loop (HIL) testing
- Embedded system validation
- Test specification design
- Failure analysis and system-level debugging

The goal was to:
- Translate structured test architecture principles into the web domain
- Apply abstraction layers similar to hardware interface layers (BasePage concept)
- Implement controlled test lifecycle management
- Design a scalable and CI-ready automation framework

AI tools were used as a technical assistant for architectural iteration and knowledge mapping, 
while implementation decisions, structure and refinement were engineered deliberately.

This project represents a structured domain transition rather than a tutorial exercise.

📌 Purpose
This project was created to demonstrate practical knowledge of UI automation architecture beyond basic Selenium scripting.

It focuses on:

- Test scalability

- Maintainability

- CI readiness

- Clean project structure

👤 Author
Stefan Janackovic