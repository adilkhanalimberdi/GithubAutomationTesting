import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_for_specific_username(search_page):
    search_page.search_users("torvalds")

    assert search_page.has_results(), \
        "Searching for 'torvalds' should return at least one user result"
    assert "torvalds" in search_page.driver.page_source.lower(), \
        "The username 'torvalds' should appear somewhere in search results"
    assert "type=users" in search_page.get_current_url() or \
           "users" in search_page.get_current_url(), \
        "URL should indicate a user-type search"
