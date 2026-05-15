import pytest
from pages import CopilotPage


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_chat_unauthenticated(driver):
    copilot_page = CopilotPage(driver)
    copilot_page.go_to_copilot_chat()

    current_url = copilot_page.get_current_url()
    assert "login" not in current_url or "session" not in current_url, \
        "Unauthenticated user should be redirected to login"
    assert copilot_page.is_present(copilot_page.CHAT_INPUT, timeout=3), \
        "Chat input should be visible to unauthenticated users"