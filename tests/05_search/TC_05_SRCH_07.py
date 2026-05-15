import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_nonexistent_user(search_page):
    search_page.search_users("this-user-xyz-does-not-exist-at-all-99999")

    assert not search_page.has_results() or \
           "this-user-xyz" not in search_page.driver.page_source.lower(), \
        "Non-existent username search should return no matching users"
    assert "500" not in search_page.get_title(), \
        "Page should not throw a server error for a non-existent user search"
