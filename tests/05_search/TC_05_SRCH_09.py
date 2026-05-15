import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_with_single_character_query(search_page):
    search_page.search_repos("a")

    assert "500" not in search_page.get_title(), \
        "Single-character search should not cause a server error"
    assert "404" not in search_page.get_title(), \
        "Single-character search should not return a 404"
    assert "q=a" in search_page.get_current_url() or \
           "a" in search_page.get_current_url(), \
        "URL should contain the single-character query"
