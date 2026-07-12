import pytest
from pages.login_page import LoginPage
from pages.dashboard_page import DashboardPage
from utilities.config import BASE_URL, USERNAME, PASSWORD
import time


def test_01_successful_login(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.login(USERNAME, PASSWORD)

    assert login_page.is_login_successful()


def test_02_unsuccessful_login(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.login("invaliduser", "invalidpassword")

    assert login_page.is_login_failed()


def test_03_validate_username_password_fields(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    assert login_page.is_displayed(login_page.USERNAME)
    assert login_page.is_displayed(login_page.PASSWORD)


def test_04_validate_login_button(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    assert login_page.is_displayed(login_page.LOGIN_BUTTON)


def test_05_logout(driver):
    driver.get(BASE_URL)

    login_page = LoginPage(driver)
    login_page.login(USERNAME, PASSWORD)

    dashboard_page = DashboardPage(driver)
    dashboard_page.close_popup()
    dashboard_page.logout()