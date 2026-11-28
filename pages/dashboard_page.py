import allure
from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class DashboardPage(BasePage):
    WELCOME = (By.ID, "welcome-message")
    LOGOUT = (By.ID, "logout-link")

    def get_welcome(self):
        return self.text_of(self.WELCOME)

    def logout(self):
        with allure.step("Log out"):
            self.click(self.LOGOUT)
