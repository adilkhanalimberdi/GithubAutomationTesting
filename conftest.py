import time

import pytest, os
from selenium import webdriver


USERNAME = os.getenv("USERNAME")
PASSWORD = os.getenv("PASSWORD")

TEST_USERNAME = os.getenv("TEST_USERNAME")
TEST_REPO_NAME = os.getenv("TEST_REPO_NAME")

PUBLIC_OWNER = "torvalds"
PUBLIC_REPO  = "linux"

TARGET_USER  = "defunkt"

TS = str(int(time.time()))
BASE_REPO = f"auto-test-repo-{TS}"

FILE_MANAGEMENT_TEST_REPO = "FILE_MANAGEMENT_TESTING_REPOSITORY"
FILE_MANAGEMENT_TEST_BRANCH = "main"


@pytest.fixture(scope='session')
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()

    yield driver

    driver.quit()


@pytest.fixture(scope='session')
def logged_in_driver(driver):
    from pages import LoginPage
    page = LoginPage(driver)
    page.open()
    page.enter_credentials(USERNAME, PASSWORD)
    page.click_login()

    assert (driver.current_url == "https://github.com/"), "LOGIN FAILED"
    yield driver


@pytest.fixture(scope="module")
def login_page(logged_in_driver):
    from pages import LoginPage
    return LoginPage(logged_in_driver)


@pytest.fixture(scope="module")
def profile_page(logged_in_driver):
    from pages import ProfilePage
    return ProfilePage(logged_in_driver)


@pytest.fixture(scope="module")
def repo_page(logged_in_driver):
    from pages import RepoPage
    return RepoPage(logged_in_driver)


@pytest.fixture(scope="module")
def file_page(logged_in_driver):
    from pages import FilePage
    return FilePage(logged_in_driver)


@pytest.fixture(scope="module")
def search_page(logged_in_driver):
    from pages import SearchPage
    return SearchPage(logged_in_driver)


@pytest.fixture(scope="module")
def copilot_page(logged_in_driver):
    from pages import CopilotPage
    return CopilotPage(logged_in_driver)


@pytest.fixture(scope="module")
def social_page(logged_in_driver):
    from pages import SocialPage
    return SocialPage(logged_in_driver)


@pytest.fixture(scope="session")
def repo_info():
    return {
        "owner": TEST_USERNAME,
        "name":  TEST_REPO_NAME,
    }
