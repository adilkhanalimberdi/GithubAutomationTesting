import pytest
from conftest import USERNAME, PASSWORD
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_login_redirects_to_dashboard(driver):
    page = LoginPage(driver)
    page.login(USERNAME, PASSWORD)

    url = page.get_current_url()
    assert "github.com" in url and "login" not in url, \
        "Should redirect away from login page to dashboard"
    assert page.is_logged_in(), \
        "User should be authenticated on the dashboard"
