import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_update_display_name(profile_page):
    new_name = "Test Automation User"
    profile_page.update_display_name(new_name)

    assert profile_page.is_save_successful(), \
        "Success flash should appear after saving display name"
    assert "settings/profile" in profile_page.get_current_url(), \
        "Should remain on settings page after save"

    profile_page.go_to_settings()
    assert new_name in profile_page.get_attribute(profile_page.NAME_INPUT, "value"), \
        "Updated name should persist and appear in the input field"
