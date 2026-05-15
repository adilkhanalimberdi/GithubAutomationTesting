import pytest
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_login_with_empty_credentials(driver):
    page = LoginPage(driver)
    page.open()
    page.click_login()

    assert "login" in page.get_current_url(), \
        "Empty form submission should keep user on /login"
    assert not page.is_present(page.AVATAR_MENU, timeout=3), \
        "No session should be created with empty credentials"