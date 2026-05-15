import pytest
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_register_new_account_flow(driver):
    page = LoginPage(driver)
    page.go_to_register()

    assert "signup" in page.get_current_url(), \
        "URL should contain '/signup'"
    assert page.is_present(page.REG_EMAIL), \
        "Email input should be present on the registration page"
    assert page.is_present(page.REG_BUTTON), \
        "Continue button should be present on the registration page"
