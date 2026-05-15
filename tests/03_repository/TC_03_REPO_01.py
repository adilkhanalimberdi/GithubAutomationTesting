import time, pytest
from conftest import BASE_REPO


# @pytest.mark.test
@pytest.mark.repository
def test_create_public_repo_with_readme(repo_page):
    repo_name = f"pub-{BASE_REPO}"
    repo_page.create_repo(repo_name, description="Public test repo", private=False, init_readme=True)

    assert repo_name.lower() in repo_page.get_current_url().lower(), \
        "URL should contain the new repo name after creation"
    assert repo_page.is_public(), \
        "Repository should show a 'Public' badge"
