# Python UI Automation Framework

A web UI test automation framework built using Python, Pytest, and Playwright, following the Page Object Model (POM) design pattern.

This project automates web application testing on the [SauceDemo](https://www.saucedemo.com/) demo application. It demonstrates practical skills in UI automation, test organisation, reusable components, test data management, reporting, and Continuous Integration.

## Project Overview

The framework is designed to make automated UI tests organised, reusable, maintainable, and easy to execute.

### Key Features

- **Python:** Programming language used for test automation.
- **Pytest:** Test framework for organising and executing test cases.
- **Playwright:** Browser automation and web UI interaction.
- **Page Object Model (POM):** Separates page interactions from test scenarios.
- **Pytest Fixtures:** Provides reusable test setup and browser page resources.
- **Test Data Management:** Maintains test credentials and data separately from test scripts.
- **HTML Reporting:** Generates detailed test execution reports using `pytest-html`.
- **GitHub Actions:** Automates test execution through a CI workflow.

## Technologies and Tools

| Technology     | Purpose                 |
| -------------- | ----------------------- |
| Python         | Programming language    |
| Pytest         | Test framework          |
| Playwright     | Browser automation      |
| Pytest-HTML    | HTML test reporting     |
| Git            | Version control         |
| GitHub         | Source code management  |
| GitHub Actions | CI automation           |
| VS Code        | Development environment |

## Project Structure

```text
Python-UI-Automation/
│
├── .github/
│   └── workflows/
│       └── playwright-tests.yml
│
├── pages/
│   ├── cart_page.py
│   ├── checkOut_page.py
│   ├── inventory_page.py
│   ├── login_page.py
│   └── product_page.py
│
├── tests/
│   ├── test_login.py
│   ├── test_products.py
│   ├── test_cart.py
│   └── test_checkout.py
│
├── test_data/
│   ├── __init__.py
│   └── users.py
│
├── reports/
│
├── config.py
├── conftest.py
├── pytest.ini
├── requirements.txt
├── .gitignore
└── README.md
```

*Note: The structure above represents the intended framework organisation. Adjust filenames to match the actual files in the repository.*

## Test Application

**Application:** [SauceDemo – Swag Labs](https://www.saucedemo.com/)

The framework covers web application functionality such as:

- User login with valid and invalid credentials.
- Products page verification.
- Product availability and interactions.
- Adding products to the shopping cart.
- Shopping cart functionality.
- Checkout-related functionality.

## Framework Design

### 1. Page Object Model

Each application page has a dedicated Python class containing its locators and reusable interaction methods.

This reduces code duplication and makes test maintenance easier.

### 2. Pytest Fixtures

Reusable fixtures are maintained in `conftest.py` to provide page objects and shared test resources.

### 3. Test Data Management

Test data, including user credentials, is maintained separately in the `test_data/` directory.

### 4. Centralised Configuration

Application configuration, including the base URL, is maintained in `config.py`.

### 5. HTML Test Reporting

The framework uses `pytest-html` to generate reports containing test execution results.

### 6. GitHub Actions – Continuous Integration

GitHub Actions is configured to execute automated tests when code is pushed to the main branch or a pull request targets the main branch.

The workflow performs the following steps:

1. Checks out the repository.
2. Sets up Python.
3. Installs project dependencies.
4. Installs the Playwright Chromium browser.
5. Executes automated tests.
6. Uploads the HTML test report as a workflow artifact.

## Getting Started

### Prerequisites

- Python 3.12
- Git
- Visual Studio Code (recommended)

### 1. Clone the Repository

```bash
git clone https://github.com/HashanPerera/Python-UI-Automation.git
```

### 2. Navigate to the Project Directory

```bash
cd Python-UI-Automation
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

**Windows:**

```bash
.\venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Install Playwright Browser

```bash
playwright install chromium
```

## Running the Tests

Execute the complete test suite:

```bash
pytest -v
```

Execute a specific test file:

```bash
pytest tests/test_login.py -v
```

## Generating HTML Reports

Run the following command:

```bash
pytest -v --html=reports/report.html --self-contained-html
```

After execution, open `reports/report.html` in your browser to view the test results.

## Continuous Integration

This project uses GitHub Actions to execute automated tests on GitHub.

To view workflow executions:

1. Open this GitHub repository.
2. Navigate to the **Actions** tab.
3. Select the Python UI Automation workflow.
4. Review the execution results.
5. Download the HTML test report from the workflow artifacts.

## Learning Outcomes

Through this project, I have practised:

- Python-based UI test automation.
- Writing automated tests using Pytest.
- Browser automation using Playwright.
- Implementing the Page Object Model.
- Creating and using Pytest fixtures.
- Managing reusable test data.
- Generating HTML test reports.
- Configuring GitHub Actions for CI.

## Author

**Hashan Perera**

GitHub: [https://github.com/HashanPerera](https://github.com/HashanPerera)

---

*This is a personal learning and portfolio project developed to practise and demonstrate software test automation skills.*
