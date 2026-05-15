import pytest


# @pytest.mark.test
@pytest.mark.copilot
@pytest.mark.xfail(reason="Copilot may or may not support special-character-only input; behavior TBD")
def test_copilot_send_special_characters_only(copilot_page):
    copilot_page.go_to_copilot_chat()
    copilot_page.send_message("!@#$%^&*()_+{}|:<>?[]\\;',./`~")
    copilot_page.wait_for_response(timeout=20)

    has_reply = copilot_page.has_response()
    has_error = copilot_page.is_visible(copilot_page.CHAT_ERROR_MSG, timeout=3)
    assert has_reply or has_error, \
        "App should respond or show error for special-char-only input"
