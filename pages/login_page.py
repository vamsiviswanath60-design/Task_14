from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class LoginPage(BasePage):

    USERNAME = (By.XPATH, "//input[@placeholder='Enter your mail']")
    PASSWORD = (By.XPATH, "//input[@placeholder='Enter your password ']")
    LOGIN_BUTTON = (By.XPATH, "//button[@type='submit']")
    ERROR_MESSAGE = (By.XPATH, "//div[contains(@class,'error')]")

    def enter_username(self, username):
        self.enter_text(self.USERNAME, username)

    def enter_password(self, password):
        self.enter_text(self.PASSWORD, password)

    def click_login(self):
        self.click(self.LOGIN_BUTTON)

        # Wait until the page changes after login
        try:
            self.wait.until(lambda driver: "login" not in driver.current_url.lower())
        except TimeoutException:
            pass

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    def is_login_successful(self):
        try:
            self.wait.until(lambda driver: "login" not in driver.current_url.lower())
            return True
        except TimeoutException:
            return False

    def is_login_failed(self):
        try:
            return self.is_displayed(self.ERROR_MESSAGE)
        except TimeoutException:
            return False