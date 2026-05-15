import pytest
from conftest import USERNAME


# @pytest.mark.test
@pytest.mark.social
def test_fork_private_repo_without_permission(social_page):
    social_page.open(f"/{USERNAME}/private-test-repo-that-does-not-exist")

    assert (
            "Page not found" in social_page.get_title() or
            "not found" in social_page.driver.page_source.lower()
    ), "Accessing a private/non-existent repo should show 404"
    assert not social_page.is_present(social_page.FORK_BUTTON, timeout=3), \
        "Fork button should not be visible on a 404/private repo page"
