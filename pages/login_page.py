import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME = (By.ID, "username")
    PASSWORD = (By.ID, "password")
    LOGIN_BTN = (By.ID, "login-button")
    ERROR = (By.ID, "error-message")
    FLASH = (By.ID, "flash-message")
    REGISTER_LINK = (By.ID, "register-link")

    def open(self):
        self.open_url("/login")
        return self

    def login(self, username, password):
        with allure.step(f"Login as '{username}'"):
            self.type(self.USERNAME, username)
            self.type(self.PASSWORD, password)
            self.click(self.LOGIN_BTN)
        return self

    def get_error(self):
        return self.text_if_present(self.ERROR)

    def get_flash(self):
        return self.text_if_present(self.FLASH)

    def go_to_register(self):
        self.click(self.REGISTER_LINK)
