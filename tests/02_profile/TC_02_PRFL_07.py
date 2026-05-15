import pytest
from pages import ProfilePage


# @pytest.mark.test
@pytest.mark.profile
def test_settings_inaccessible_when_logged_out(driver):
    page = ProfilePage(driver)
    page.go_to_settings()

    assert "settings/profile" not in page.get_current_url(), \
        "Unauthenticated user should be redirected away from settings"
    assert not page.is_present(page.SAVE_BUTTON, timeout=3), \
        "Save button should not be accessible to unauthenticated users"
