import pytest
from pages import LoginPage
from conftest import USERNAME, PASSWORD


# @pytest.mark.test
@pytest.mark.auth
def test_login(driver):
    page = LoginPage(driver)
    page.login(USERNAME, PASSWORD)

    assert "login" not in page.get_current_url(), \
        "URL should not stay on /login after successful login"
    assert page.is_logged_in(), \
        "Avatar/profile menu should be visible after login"
    assert "Sign in" not in page.get_title(), \
        "Page title should not say 'Sign in' for a logged-in user"