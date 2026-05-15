import pytest
from conftest import USERNAME
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_login_with_wrong_password(driver):
    page = LoginPage(driver)
    page.login(USERNAME, "WrongPassword999!")

    assert "session" in page.get_current_url(), \
        "User should go to /session when entering wrong password"
    assert page.is_visible(page.ERROR_MSG), \
        "Error message should be visible for wrong password"
    assert not page.is_present(page.AVATAR_MENU, timeout=3), \
        "Avatar menu should NOT appear after failed login"
