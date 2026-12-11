# DST Incentive Portal - Playwright Python Tests

## Project structure

- `pages/`: Page Object Model classes and page locators/actions.
- `tests/`: Pytest test cases.
- `test_data/`: Scenario input and expected-result data.
- `utilities/`: Reusable verification/report helpers.
- `reports/`: Generated pytest-html reports.
- `screenshots/`: Reserved for test screenshots.
- `logs/`: Reserved for execution logs.
- `config.py`: Portal URLs.
- `conftest.py`: Shared Playwright/Pytest browser fixtures.
- `pytest.ini`: Pytest discovery and HTML report configuration.

## Setup on Windows PowerShell

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python -m playwright install chromium
```

If the virtual environment already exists, activate it instead of recreating it.

## Run all scenarios

```powershell
python -m pytest
```

The HTML report is generated at `reports/QA_Execution_Report.html`.

## Run one scenario

```powershell
python -m pytest -k "SC3"
```

## Important notes

- The current tests retain the existing portal URLs, form values, calendar interactions, eligibility messages, and revoke workflow from the supplied project.
- Eligible scenarios verify the unit type in the eligibility popup. Ineligible scenarios verify the alert message.
- The revoke action is submitted for eligible test applications. A final revoked-status assertion is not included because the supplied project did not contain a verified post-revoke status locator.
- Live portal execution requires access to the test portal and a working authenticated session/network from the user's machine.
