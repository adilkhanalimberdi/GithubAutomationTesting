import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_send_empty_message_blocked(copilot_page):
    copilot_page.go_to_copilot_chat()
    copilot_page.start_new_conversation()

    send_btn = copilot_page.find_element(copilot_page.CHAT_SEND_BTN)
    is_disabled = send_btn.get_attribute("disabled") is not None

    if not is_disabled:
        copilot_page.send_empty_message()

    assert is_disabled or not copilot_page.has_response(), \
        "Empty message should not produce a response"
