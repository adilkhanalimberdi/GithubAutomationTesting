import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_repos_by_keyword_returns_results(search_page):
    search_page.search_repos("selenium automation")

    assert "selenium" in search_page.get_current_url().lower(), \
        "URL should contain the search query"
    assert search_page.has_results(), \
        "At least one repository result should appear for 'selenium automation'"
    assert search_page.get_result_count() > 0, \
        f"Result count should be greater than zero, but found {search_page.get_result_count()}"
