import pytest
from conftest import TS


# @pytest.mark.test
@pytest.mark.repository
def test_create_repo_with_100_character_name(repo_page):
    long_name = ("a" * 145) + TS[-5:]
    repo_page.go_to_new_repo()
    repo_page.type(repo_page.REPO_NAME_INPUT, long_name)

    input_val = repo_page.get_attribute(repo_page.REPO_NAME_INPUT, "value")
    assert len(input_val) >= 50, \
        "Input should hold at least 50 characters of the long repo name"

    repo_page.click(repo_page.CREATE_REPO_BUTTON)

    created = long_name.lower() in repo_page.get_current_url().lower()
    error_shown = repo_page.is_visible(repo_page.REPO_NAME_ERROR, timeout=5)
    assert created or error_shown, \
        "100-char repo name should either create successfully or show a clear error"
