# QA Automation – Authentication Module

## Project Overview

This project implements automated testing for a web application’s **authentication module** using **Python, Selenium WebDriver, and Pytest**.
The automation suite validates login functionality, error handling, and the forgot-password workflow, following standard **enterprise QA automation practices**.

## Application Under Test

**Demo Web Application:**
The Internet (Herokuapp)

* Login Page
* Forgot Password Page
* Error Message Validations

**URLs Used**

* Login: [https://the-internet.herokuapp.com/login](https://the-internet.herokuapp.com/login)
* Forgot Password: [https://the-internet.herokuapp.com/forgot_password](https://the-internet.herokuapp.com/forgot_password)

**Valid Credentials**

* Username: `tomsmith`
* Password: `SuperSecretPassword!`

## Tools & Technologies

* Python 3.12
* Selenium WebDriver
* Pytest
* Pytest-HTML (reporting)
* WebDriver Manager
* Google Chrome

## Project Structure

```
qa_auth_automation/
│
├── conftest.py              # Pytest WebDriver fixture
├── pytest.ini               # Pytest configuration
├── requirements.txt         # Project dependencies
│
├── utils/
│   ├── config.py            # Application URLs
│   └── test_data.py         # Test data (valid & invalid credentials)
│
├── pages/
│   ├── login_page.py        # Login Page Object
│   └── forgot_password_page.py  # Forgot Password Page Object
│
├── tests/
│   ├── test_login.py        # Login test cases
│   └── test_forgot_password.py  # Forgot Password test case
│
├── reports/
│   └── report.html          # HTML execution report
```

## Test Scenarios Covered

### Login Functionality

* Login with valid credentials
* Login with invalid credentials
* Login with empty credentials
* Validation of error messages

### Forgot Password Workflow

* Navigate to Forgot Password page
* Submit email
* Validate response message

## Key Features

* Page Object Model (POM) design
* Data-driven testing using Pytest parametrization
* Reusable WebDriver fixtures
* Proper synchronization using waits
* HTML execution reports
* Clean test isolation and teardown

## How to Set Up and Run the Project

### 1. Clone or Download the Project

Place the project folder in your local system.

### 2. Create and Activate Virtual Environment

```bash
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```


### 4. Run Test Cases

```bash
pytest
```

### 5. View Test Report

After execution, open:

```
reports/report.html
```

This report shows:

* Test execution status
* Pass/fail summary
* Execution time

## Mapping to Case Study Tasks

| Case Study Task                  | Status    |
| -------------------------------- | --------- |
| Automate login (valid & invalid) | Completed |
| Validate error messages          | Completed |
| Automate Forgot Password         | Completed |
| Use Pytest framework             | Completed |
| Reusable fixtures & utilities    | Completed |
| Generate reports                 | Completed |
| Handle synchronization issues    | Completed |

## Expected Outcomes Achieved

* Designed and executed automated test cases
* Used Selenium WebDriver for browser automation
* Applied Pytest fixtures, assertions, and parametrization
* Generated execution reports
* Handled exceptions and edge cases
* Followed real-world enterprise QA workflows

## Conclusion

This project successfully fulfills **all requirements of Case Study 2**.
It demonstrates practical knowledge of **QA Automation, Selenium, Pytest, and enterprise-level testing practices**, and reflects readiness for **HCL QA / Automation roles**.
