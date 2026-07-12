from selenium.webdriver.common.by import By
from selenium.common.exceptions import TimeoutException
from pages.base_page import BasePage


class DashboardPage(BasePage):

    CLOSE_BUTTON = (By.XPATH, "//button[@aria-label='Close popup']")
    PROFILE = (By.XPATH, "//p[@class='avatar-profile-name d-flex fs-normal m-0']")
    LOGOUT = (By.XPATH, "//div[contains(text(),'Log out')]")

    def close_popup(self):
        try:
            self.click(self.CLOSE_BUTTON)
        except TimeoutException:
            pass

    def click_profile(self):
        self.click(self.PROFILE)

    def click_logout(self):
        self.click(self.LOGOUT)

    def logout(self):
        self.close_popup()
        self.click_profile()
        self.click_logout()