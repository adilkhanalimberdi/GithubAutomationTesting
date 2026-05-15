import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_new_conversation_clears_chat(copilot_page):
    copilot_page.go_to_copilot_chat()
    copilot_page.send_message("Hello Copilot")
    copilot_page.wait_for_response(timeout=30)

    copilot_page.start_new_conversation()

    assert "copilot" in copilot_page.get_current_url().lower(), \
        "Should remain on the Copilot page after new conversation"
    chat_input = copilot_page.find_element(copilot_page.CHAT_INPUT)
    assert chat_input.get_attribute("value") == "" or chat_input.text == "", \
        "Chat input should be cleared in a new conversation"
