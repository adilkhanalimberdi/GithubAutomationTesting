import pytest
from conftest import USERNAME, PASSWORD
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_logout_destroys_session(driver):
    page = LoginPage(driver)
    page.login(USERNAME, PASSWORD)

    assert page.is_logged_in(), "Pre-condition: must be logged in before testing logout"

    page.logout()

    assert page.is_logged_out(), \
        "'Sign in' button should be visible after logout"
    assert page.is_logged_in() is False, \
        "Avatar menu should not be present after logout"
