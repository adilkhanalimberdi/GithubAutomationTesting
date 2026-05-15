import pytest
from conftest import USERNAME, BASE_REPO


# @pytest.mark.test
@pytest.mark.repository
def test_delete_repo_with_wrong_confirmation(repo_page):
    repo_name = f"del-fail-{BASE_REPO}"
    repo_page.create_repo(repo_name, init_readme=True)

    repo_page.go_to_repo_settings(USERNAME, repo_name)
    repo_page.click(repo_page.DELETE_BUTTON)
    repo_page.click(repo_page.DELETE_CONFIRM_BUTTON)
    repo_page.click(repo_page.DELETE_CONFIRM_BUTTON)
    repo_page.type(repo_page.DELETE_VERIFICATION_INPUT, "WRONG_PHRASE")

    confirm_btn = repo_page.find_element(repo_page.DELETE_CONFIRM_BUTTON)
    is_disabled = confirm_btn.get_attribute("disabled") is not None
    assert is_disabled, \
        "Confirm delete button should be disabled when wrong phrase is entered"
