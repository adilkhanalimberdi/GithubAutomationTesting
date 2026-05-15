import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_with_multiple_language_filters(search_page):
    search_page.open("/search?q=automation&type=repositories&l=Python&l=JavaScript")

    assert "500" not in search_page.get_title(), \
        "Multi-language filter search should not cause a server error"
    assert "404" not in search_page.get_title(), \
        "Multi-language filter search should not return a 404"
    assert "q=automation" in search_page.get_current_url(), \
        "URL should still contain the original search query"
