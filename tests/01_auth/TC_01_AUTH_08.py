import pytest
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_register_with_invalid_email_format(driver):
    page = LoginPage(driver)
    page.go_to_register()
    page.type(page.REG_EMAIL, "not-an-email")
    page.type(page.REG_PASSWORD, "not-a-password")
    page.type(page.REG_USERNAME, "not-a-username")

    assert page.find_element(page.ALERT_SVG) is not None, \
        "Alert should appear"
    assert "signup" in page.get_current_url(), \
        "Should stay on /signup after invalid email"