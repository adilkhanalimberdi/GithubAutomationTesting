import pytest
from conftest import TS


# @pytest.mark.test
@pytest.mark.repository
def test_create_repo_spaces_auto_converted_to_hyphens(repo_page):
    repo_page.go_to_new_repo()

    typed_name = f"my repo with spaces {TS}"
    expected_name = f"my-repo-with-spaces-{TS}"

    name_input = repo_page.find_element_clickable(repo_page.REPO_NAME_INPUT)
    name_input.clear()
    name_input.send_keys(typed_name)

    validation_message = repo_page.find_element(repo_page.REPO_VALIDATION_MSG)
    assert validation_message is not None, \
        "The validation message should appear"

    repo_page.click(repo_page.CREATE_REPO_BUTTON)
    repo_page.wait_for_url_contains(expected_name)

    assert expected_name.lower() in repo_page.get_current_url().lower(), \
        f"Created repo URL should use the hyphenated name '{expected_name}'"
