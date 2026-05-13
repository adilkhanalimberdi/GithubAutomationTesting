import os
from pages.login_page import LoginPage

USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")


def test_login(driver):
    page = LoginPage(driver)
    page.open()

    page.enter_credentials(USERNAME, PASSWORD)
    page.click_login()

    assert driver.current_url == "https://github.com/"