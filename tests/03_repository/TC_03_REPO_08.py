import pytest


# @pytest.mark.test
@pytest.mark.repository
def test_create_repo_with_empty_name(repo_page):
    repo_page.go_to_new_repo()
    repo_page.click(repo_page.CREATE_REPO_BUTTON)

    assert "new" in repo_page.get_current_url() or \
           repo_page.is_visible(repo_page.REPO_NAME_ERROR, timeout=5), \
        "Empty repo name should be blocked by validation"
