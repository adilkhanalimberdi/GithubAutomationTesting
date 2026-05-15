import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_filter_by_language(search_page):
    search_page.search_with_language("web scraping", "Python")

    assert "l=Python" in search_page.get_current_url() or \
           "language" in search_page.get_current_url().lower(), \
        "URL should reflect the Python language filter"
    assert search_page.has_results(), \
        "Filtered results should still appear for 'web scraping' in Python"
    assert "404" not in search_page.get_title(), \
        "Page should not return a 404 after applying a language filter"
