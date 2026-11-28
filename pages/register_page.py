import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    USERNAME = (By.ID, "username")
    EMAIL = (By.ID, "email")
    PASSWORD = (By.ID, "password")
    REGISTER_BTN = (By.ID, "register-button")
    ERROR = (By.ID, "error-message")

    def open(self):
        self.open_url("/register")
        return self

    def register(self, username, email, password):
        with allure.step(f"Register user '{username}' / '{email}'"):
            self.type(self.USERNAME, username)
            self.type(self.EMAIL, email)
            self.type(self.PASSWORD, password)
            self.click(self.REGISTER_BTN)
        return self

    def get_error(self):
        return self.text_if_present(self.ERROR)
