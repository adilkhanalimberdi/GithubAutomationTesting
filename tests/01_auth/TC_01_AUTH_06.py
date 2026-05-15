import pytest
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_login_with_nonexistent_username(driver):
    page = LoginPage(driver)
    page.open()
    page.enter_username("this_user_does_not_exist_xyz_99")
    page.click_login()

    assert "session" in page.get_current_url(), \
        "Should go to /session for non-existent username"
    assert page.is_visible(page.ERROR_MSG), \
        "Error message should appear for non-existent username"
