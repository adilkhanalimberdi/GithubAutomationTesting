import pytest
from pages import LoginPage


# @pytest.mark.test
@pytest.mark.auth
def test_login_username_at_max_length(driver):
    max_username = "a" * 39

    page = LoginPage(driver)
    page.open()
    page.enter_username(max_username)

    input_value = page.get_attribute(page.USERNAME_FIELD, "value")
    assert len(input_value) == 39, \
        f"Input should hold all 39 characters, got {len(input_value)}"

    page.enter_password("SomePassword1!")
    page.click_login()

    assert page.is_visible(page.ERROR_MSG) or "session" in page.get_current_url(), \
        "39-char username should be submitted to the server, not blocked client-side"
