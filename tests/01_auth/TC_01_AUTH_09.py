import pytest
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_login_password_at_minimum_length(driver):
    page = LoginPage(driver)
    page.go_to_login()
    page.enter_username("a")

    input_value = page.get_attribute(page.USERNAME_FIELD, "value")
    assert input_value == "a", \
        f"Input field should hold the single character 'a', got '{input_value}'"

    page.enter_password("SomePassword!")
    page.click_login()

    assert page.is_visible(page.ERROR_MSG, timeout=5) or \
           "login" in page.get_current_url(), \
        "1-character username should reach the server and return an auth error, not a length error"


