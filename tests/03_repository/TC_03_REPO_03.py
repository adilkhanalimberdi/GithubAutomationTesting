import pytest
from conftest import USERNAME, BASE_REPO


# @pytest.mark.test
@pytest.mark.repository
def test_edit_repo(repo_page):
    repo_name = f"edit-{BASE_REPO}"
    repo_page.create_repo(repo_name, init_readme=True)

    repo_page.go_to_repo_settings(USERNAME, repo_name)
    assert repo_page.is_present(repo_page.RENAME_BUTTON), \
        "Settings save button should be present"

    new_name = f"renamed-{BASE_REPO}"
    repo_page.edit_name(new_name)
    assert new_name.lower() in repo_page.get_current_url(), \
        "Description update should complete without error"
