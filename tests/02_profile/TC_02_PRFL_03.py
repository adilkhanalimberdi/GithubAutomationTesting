import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_settings_page_loads_correctly(profile_page):
    profile_page.go_to_settings()

    assert "settings/profile" in profile_page.get_current_url(), \
        "URL should contain '/settings/profile'"
    assert profile_page.is_present(profile_page.NAME_INPUT), \
        "Name input should be present on settings page"
    assert profile_page.is_present(profile_page.BIO_INPUT), \
        "Bio input should be present on settings page"
    assert profile_page.is_present(profile_page.SAVE_BUTTON), \
        "Save button should be present on settings page"
