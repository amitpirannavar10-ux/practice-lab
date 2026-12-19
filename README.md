# Automation Practice Lab

## One-time setup
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install

## Run
source venv/bin/activate
python app.py

Open http://localhost:5001  (UI)  |  http://localhost:5001/api/health  (API)
Login: admin / Admin@123
Test cases: see TESTCASES.md

# Playwright + Pytest Automation Framework

An end-to-end test automation framework for UI and API testing, built with **Python, Playwright and Pytest**. It uses the **Page Object Model (POM)** and runs against a local practice web application included in this repo, so no external website is needed.

## Tech Stack

- Python 3
- Playwright (UI automation)
- Pytest (test runner and fixtures)
- Requests (API testing)
- Allure (HTML reports)
- Flask (local practice app with UI and REST API)

## Features

- Page Object Model with a shared `BasePage`
- Reusable fixtures in `conftest.py` (setup, teardown, API client, auth token)
- UI tests: locators, forms, dropdowns, multi-select, date input, dialogs, frames, file upload, drag and drop
- API tests: CRUD, authentication, pagination, validation, negative and boundary cases
- Per-test logging to the terminal and to `reports/test.log`
- Allure report generated automatically after every run (pass or fail)
- Screenshot, page URL and HTML attached to the report on UI failures
- Each API request and response attached to the report
- Test data reset before every test, so tests are independent
- Configurable base URL through an environment variable

## Project Structure

```
practice-lab/
├── app.py                 # Flask practice app (UI + REST API)
├── static/                # HTML pages: index, login, dashboard
├── conftest.py            # shared fixtures, logging and Allure hooks
├── pytest.ini             # pytest and Allure configuration
├── requirements.txt
├── pages/                 # Page objects
│   ├── base_page.py
│   ├── login_page.py
│   └── dashboard_page.py
├── tests/
│   ├── ui/                # Playwright UI tests
│   └── api/               # API tests
├── utils/
│   └── logger.py
└── TESTCASES.md           # 50 UI + 50 API test case designs
```

## Setup

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>

python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
playwright install

brew install allure        # report viewer (macOS)
```

## Run the Practice App

The tests start the app automatically if it is not running. To run it yourself:

```bash
python app.py
```

- UI: http://localhost:5001
- Login page: http://localhost:5001/login (username `admin`, password `Admin@123`)
- API health check: http://localhost:5001/api/health

## Run the Tests

```bash
pytest                       # all tests
pytest -m ui                 # UI tests only
pytest -m api                # API tests only
pytest -m ui --headed        # UI tests with a visible browser
pytest tests/ui/test_login.py -k "invalid"   # filter by file or name
```

To test a different environment:

```bash
BASE_URL=http://localhost:8000 pytest
```

## Reports and Logs

- Live logs print in the terminal for every test, and are saved in `reports/test.log`.
- An Allure report is generated in `reports/allure-report` after every run.

```bash
allure open reports/allure-report      # view the report
OPEN_REPORT=1 pytest                   # run tests and open the report automatically
```

Open the report with `allure open`. Opening `index.html` directly shows a blank page, because Allure needs a local server.

## Practice App: API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/login` | Login, returns a token |
| GET | `/api/users` | List users (`page`, `limit`, `q`) |
| GET | `/api/users/<id>` | Get one user |
| POST | `/api/users` | Create a user (token required) |
| PUT / PATCH | `/api/users/<id>` | Update a user (token required) |
| DELETE | `/api/users/<id>` | Delete a user (token required) |
| POST | `/api/reset` | Reset the data |

## Test Cases

`TESTCASES.md` has 50 UI and 50 API test case designs. They cover positive, negative and boundary scenarios.

## Author

<Your Name> | <LinkedIn URL> | <Email>