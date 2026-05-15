import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_send_valid_message(copilot_page):
    copilot_page.go_to_copilot_chat()
    copilot_page.send_message("What is Python?")
    copilot_page.wait_for_response(timeout=30)

    assert copilot_page.has_response(), \
        "A Copilot response bubble should appear after sending a message"
    response_text = copilot_page.get_latest_response_text()
    assert len(response_text) > 0, \
        "Copilot response text should not be empty"