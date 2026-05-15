import pytest


# @pytest.mark.test
@pytest.mark.search
def test_search_query_with_no_results(search_page):
    search_page.search_repos("zzz-this-repo-absolutely-does-not-exist-xyz-99999-abc")

    assert not search_page.has_results(), \
        "A nonsense query should return zero repository results"
    assert search_page.get_result_count() == 0, \
        "Result should be equals to zero"
