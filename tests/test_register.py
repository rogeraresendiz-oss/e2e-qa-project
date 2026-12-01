import allure
import pytest
from pages.login_page import LoginPage
from pages.register_page import RegisterPage


@pytest.fixture
def register_page(driver):
    return RegisterPage(driver).open()


@allure.epic("Authentication")
@allure.feature("Registration")
@pytest.mark.register
class TestRegister:

    @allure.story("US-4 Register a new user")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC-05 Valid registration is saved in the database")
    @pytest.mark.smoke
    def test_tc05_valid_registration(self, driver, register_page, db, user_cleanup, unique_username):
        user_cleanup.append(unique_username)
        email = f"{unique_username}@example.com"
        register_page.register(unique_username, email, "Secret123")

        assert "Registration successful" in LoginPage(driver).get_flash()
        row = db.get_user(unique_username)
        assert row is not None, "User was not inserted in the database"
        assert row["email"] == email

    @allure.story("US-4 Register a new user")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-06 Duplicate username is rejected")
    @pytest.mark.regression
    def test_tc06_duplicate_username(self, register_page):
        register_page.register("admin", "other@example.com", "Secret123")
        assert register_page.get_error() == "Username already exists"

    @allure.issue("https://rogeliosworkspace-44149505.atlassian.net/browse/QAE2E-16", "QAE2E-16")
    @allure.story("US-5 Registration field validation")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-07 Invalid email format is rejected")
    @pytest.mark.regression
    def test_tc07_invalid_email_rejected(self, register_page, db, user_cleanup, unique_username):
        user_cleanup.append(unique_username)  # cleanup even when the bug lets it through
        register_page.register(unique_username, "not-an-email", "Secret123")
        assert register_page.get_error() == "Invalid email format", \
            "BUG-001: user registered with an invalid email"
