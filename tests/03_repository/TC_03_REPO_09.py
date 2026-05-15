import pytest
from conftest import TS


# @pytest.mark.test
@pytest.mark.repository
def test_create_repo_with_1_character_name(repo_page):
    repo_name = f"x{TS}"
    repo_page.create_repo(repo_name, init_readme=True)

    assert repo_name.lower() in repo_page.get_current_url().lower(), \
        "Single-char prefixed repo should be created and URL should reflect it"
    assert "404" not in repo_page.get_title(), \
        "Repo page should load without a 404"
