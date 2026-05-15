import pytest
from conftest import BASE_REPO


# @pytest.mark.test
@pytest.mark.repository
def test_create_private_repo(repo_page):
    repo_name = f"priv-{BASE_REPO}"
    repo_page.create_repo(repo_name, private=True, init_readme=True)

    assert repo_name.lower() in repo_page.get_current_url().lower(), \
        "URL should contain the new private repo name"
    assert repo_page.is_private(), \
        "Repository should show a 'Private' badge"
