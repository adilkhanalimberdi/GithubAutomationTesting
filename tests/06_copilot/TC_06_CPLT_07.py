import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_settings_unauthenticated_redirects(driver):
    from pages import CopilotPage
    copilot_page = CopilotPage(driver)
    copilot_page.go_to_copilot_settings()

    current_url = copilot_page.get_current_url()
    assert "settings/copilot" not in current_url, \
        "Unauthenticated user should not reach Copilot settings"
    assert not copilot_page.is_present(copilot_page.SAVE_SETTINGS_BTN, timeout=3), \
        "Save button should not be visible to unauthenticated users"
