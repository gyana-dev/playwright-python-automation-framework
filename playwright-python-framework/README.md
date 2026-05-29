# Playwright Python Automation Framework

## Tech Stack
- Python
- Playwright
- Pytest
- Allure Report
- GitHub Actions

## Framework Features
- Page Object Model (POM)
- Reusable Utilities
- Screenshot Capture
- HTML Report
- Allure Report
- GitHub CI/CD

## Install Dependencies

```bash
pip install -r requirements.txt
playwright install
```

## Run Tests

```bash
pytest -v
```

## Generate HTML Report

```bash
pytest --html=reports/report.html
```

## Generate Allure Report

```bash
pytest --alluredir=allure-results
allure serve allure-results
```