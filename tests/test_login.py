import allure
import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage

VALID_USER, VALID_PASS = "admin", "Admin123"


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).open()


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.login
class TestLogin:

    @allure.story("US-1 Login with valid credentials")
    @allure.severity(allure.severity_level.BLOCKER)
    @allure.title("TC-01 Valid login shows the dashboard")
    @pytest.mark.smoke
    def test_tc01_valid_login(self, driver, login_page):
        login_page.login(VALID_USER, VALID_PASS)
        assert "Welcome, admin" in DashboardPage(driver).get_welcome()

    @allure.story("US-1 Login with valid credentials")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-02 Wrong password shows an error")
    @pytest.mark.regression
    def test_tc02_invalid_password(self, login_page):
        login_page.login(VALID_USER, "WrongPass1")
        assert login_page.get_error() == "Invalid username or password"

    @allure.story("US-2 Login field validation")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-03 Empty fields show a required-fields error")
    @pytest.mark.regression
    def test_tc03_empty_fields(self, login_page):
        login_page.login("", "")
        assert login_page.get_error() == "Username and password are required"

    @allure.issue("https://rogeliosworkspace-44149505.atlassian.net/browse/QAE2E-17", "QAE2E-17")
    @allure.story("US-2 Login field validation")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.title("TC-04 Password is case-sensitive")
    @pytest.mark.regression
    def test_tc04_password_is_case_sensitive(self, login_page):
        login_page.login(VALID_USER, "admin123")  # wrong case on purpose
        assert login_page.get_error() == "Invalid username or password", \
            "BUG-002: login succeeded with a password in the wrong case"

    @allure.story("US-3 Logout")
    @allure.severity(allure.severity_level.NORMAL)
    @allure.title("TC-08 Logout returns to the login page")
    @pytest.mark.smoke
    def test_tc08_logout(self, driver, login_page):
        login_page.login(VALID_USER, VALID_PASS)
        DashboardPage(driver).logout()
        assert "/login" in driver.current_url
