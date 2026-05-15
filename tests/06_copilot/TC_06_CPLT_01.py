import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_chat_page_loads(copilot_page):
    copilot_page.go_to_copilot_chat()

    assert "copilot" in copilot_page.get_current_url().lower(), \
        "URL should contain 'copilot'"
    assert copilot_page.is_present(copilot_page.CHAT_INPUT), \
        "Chat input field should be present on the Copilot page"
    assert "404" not in copilot_page.get_title(), \
        "Page should not return a 404"
