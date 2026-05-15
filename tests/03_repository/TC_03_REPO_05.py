import pytest
from conftest import BASE_REPO


# @pytest.mark.test
@pytest.mark.repository
def test_create_repo_with_duplicate_name(repo_page):
    repo_name = f"dup-{BASE_REPO}"
    repo_page.create_repo(repo_name, init_readme=True)

    repo_page.create_repo(repo_name, init_readme=False)

    assert repo_page.is_visible(repo_page.ALREADY_EXISTS_ERROR, timeout=5) or \
           "new" in repo_page.get_current_url(), \
        "Duplicate repo name should produce an error"
