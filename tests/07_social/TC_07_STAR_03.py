import pytest
from conftest import USERNAME, PUBLIC_OWNER, PUBLIC_REPO
from pages import SocialPage, RepoPage


# @pytest.mark.test
@pytest.mark.social
def test_fork_a_public_repo(logged_in_driver):
    page = SocialPage(logged_in_driver)
    repo_page = RepoPage(logged_in_driver)

    if not repo_page.repo_exists(USERNAME, "linux"):
        page.fork_repo(PUBLIC_OWNER, PUBLIC_REPO)
        page.wait_for_url_contains(USERNAME, timeout=30)

    page.open(f"/{USERNAME}/linux")
    assert "forked from" in page.driver.page_source.lower(), \
        "Forked repo should show 'forked from' attribution"
    assert USERNAME.lower() in page.get_current_url().lower(), \
        "Fork URL should be under the test account"
