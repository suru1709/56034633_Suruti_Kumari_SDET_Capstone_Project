# Guru99 Bank Selenium Automation Framework

## Project Overview
This project automates the Guru99 Bank web application using Selenium WebDriver, Python, and Pytest. It follows the Page Object Model (POM) design pattern to maintain reusable, organized, and maintainable test scripts.

## Technologies Used
- Python
- Selenium WebDriver
- Pytest
- OpenPyXL
- python-dotenv
- Chrome and Microsoft Edge
- PyCharm

## Project Structure
```text
PythonProject/
│
├── pages/
│   ├── base_page.py
│   ├── login_page.py
│   └── manager_home_page.py
│
├── tests/
│   └── test_guru99_bank.py
│
├── utils/
│   ├── config_reader.py
│   └── excel_reader.py
│
├── Screenshots/
│   ├── chrome/
│   └── edge/
│
├── .env.example
├── .gitignore
├── conftest.py
├── pytest.ini
├── requirements.txt
└── TestData.xlsx
```

## Features
- Page Object Model (POM) implementation.
- Cross-browser execution using Chrome and Edge.
- Test data management using Excel.
- Configuration management using environment variables.
- Reusable page methods and Pytest fixtures.
- Screenshot evidence for test execution.

## Test Scenarios
1. Verify the login page title.
2. Verify the visibility of login page elements.
3. Verify successful login using valid credentials.
4. Verify the manager page title after login.
5. Verify the visibility of Manager and New Customer links.

## Prerequisites
- Python installed.
- Google Chrome or Microsoft Edge browser.
- PyCharm or any Python IDE.
- Git installed.

## Execution

Run all test cases:
```bash
pytest -v
```

Run tests with console output:
```bash
pytest -v -s
```

## Screenshots
Screenshots captured during test execution are available in the `Screenshots` folder, organized by browser.

## Application Under Test
https://demo.guru99.com/V4/

## Author
Suruti Kumari
