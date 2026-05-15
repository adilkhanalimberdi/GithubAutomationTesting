import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_settings_page_loads(copilot_page):
    copilot_page.go_to_copilot_settings()

    assert "settings/copilot" in copilot_page.get_current_url().lower(), \
        "URL should contain 'settings/copilot'"
    assert copilot_page.is_settings_page_loaded(), \
        "Save settings button should be present"
    assert "404" not in copilot_page.get_title(), \
        "Settings page should not return a 404"
