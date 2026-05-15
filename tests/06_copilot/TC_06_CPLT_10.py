import pytest


# @pytest.mark.test
@pytest.mark.copilot
def test_copilot_send_very_long_message(copilot_page):
    copilot_page.go_to_copilot_chat()

    long_message = "Explain this: " + ("a " * 2500)
    chat_input = copilot_page.find_element_clickable(copilot_page.CHAT_INPUT)
    chat_input.click()
    chat_input.send_keys(long_message)

    actual_value = chat_input.get_attribute("value") or chat_input.text
    assert len(actual_value) >= 100, \
        "Input field should hold at least 100 characters of the long message"

    copilot_page.click(copilot_page.CHAT_SEND_BTN)
    copilot_page.wait_for_response(timeout=40)

    has_reply = copilot_page.has_response()
    has_error = copilot_page.is_visible(copilot_page.CHAT_ERROR_BANNER, timeout=5)
    assert has_reply or has_error, \
        "App must respond or show an error for very long input — no silent hang"
