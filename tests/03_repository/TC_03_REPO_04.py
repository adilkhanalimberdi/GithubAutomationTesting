import pytest
from conftest import BASE_REPO, USERNAME


# @pytest.mark.test
@pytest.mark.repository
def test_rename_repo_updates_url(repo_page):
    old_name = f"old-{BASE_REPO}"
    new_name = f"new-{BASE_REPO}"
    repo_page.create_repo(old_name, init_readme=True)

    repo_page.rename_repo(USERNAME, old_name, new_name)

    repo_page.wait_for_url_contains(new_name, timeout=10)
    assert new_name.lower() in repo_page.get_current_url().lower(), \
        f"URL should contain new repo name '{new_name}' after rename"
