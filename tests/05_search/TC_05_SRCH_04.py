import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_code_within_own_repo(search_page, repo_info):
    owner = repo_info["owner"]
    repo = repo_info["name"]
    search_page.search_code("def", repo=f"{owner}/{repo}")

    assert "404" not in search_page.get_title(), \
        "Code search page should load without a 404"
    assert "code" in search_page.get_current_url().lower() or \
           "q=" in search_page.get_current_url(), \
        "URL should reflect a code search query"
