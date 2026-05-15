import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_with_only_special_characters(search_page):
    search_page.search("!@#$%^&*()")

    assert not search_page.has_results(), \
        "Special character search should not contain results"
    assert search_page.get_result_count() == 0, \
        "Special character search should be equals to zero"
