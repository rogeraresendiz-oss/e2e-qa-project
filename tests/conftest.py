import uuid
import allure
import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from utils import config
from utils.db_helper import DBHelper


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Store each phase's result on the test item so fixtures can see failures."""
    outcome = yield
    setattr(item, "rep_" + call.when, outcome.get_result())


@pytest.fixture
def driver(request):
    options = Options()
    if config.HEADLESS:
        options.add_argument("--headless=new")
    options.add_argument("--window-size=1280,900")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    drv = webdriver.Chrome(options=options)  # Selenium Manager downloads the driver
    yield drv
    rep = getattr(request.node, "rep_call", None)
    if rep is not None and rep.failed:
        allure.attach(drv.get_screenshot_as_png(), name="screenshot-on-failure",
                      attachment_type=allure.attachment_type.PNG)
    drv.quit()


@pytest.fixture(scope="session")
def db():
    helper = DBHelper()
    yield helper
    helper.close()


@pytest.fixture
def user_cleanup(db):
    """Append usernames to this list; they are deleted after the test."""
    created = []
    yield created
    for username in created:
        db.delete_user(username)


@pytest.fixture
def unique_username():
    return f"user_{uuid.uuid4().hex[:8]}"
