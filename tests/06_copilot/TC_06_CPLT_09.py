import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_send_single_character_message(copilot_page):
    copilot_page.go_to_copilot_chat()
    copilot_page.start_new_conversation()
    copilot_page.send_message("?")
    copilot_page.wait_for_response(timeout=30)

    assert copilot_page.has_response(), \
        "Copilot should respond to a single-character message"
    assert len(copilot_page.get_latest_response_text()) > 0, \
        "Response text should not be empty for single-char input"
