import pytest

from pages import SearchPage


# @pytest.mark.test
@pytest.mark.search
def test_search_without_login_still_works(driver):
    page = SearchPage(driver)
    page.search_repos("python flask")

    assert "login" not in page.get_current_url(), \
        "GitHub search should be accessible without login"
    assert "q=" in page.get_current_url() or \
           "python" in page.get_current_url().lower(), \
        "URL should contain the search query even for unauthenticated users"
    assert "500" not in page.get_title(), \
        "Search should not error for unauthenticated users"
