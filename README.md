# E2E QA Project (Flask + MySQL + Selenium/pytest/Allure)

Quick start (macOS):
    brew install python mysql allure && brew install --cask mysql-workbench google-chrome
    brew services start mysql
    python3 -m venv venv && source venv/bin/activate
    pip install -r requirements.txt
    # Create DB in Workbench: run db/schema.sql then db/create_user.sql
    python app/app.py            # terminal 1
    pytest                       # terminal 2
    allure serve allure-results  # view report

v1.0.0 has two intentional bugs: BUG-001 (email not validated), BUG-002 (password case-insensitive).
Tests TC-04 and TC-07 fail until they are fixed in v1.1.0.
