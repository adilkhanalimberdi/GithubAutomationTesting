import pytest
from conftest import PUBLIC_OWNER, PUBLIC_REPO
from pages import SocialPage


# @pytest.mark.test
@pytest.mark.social
def test_fork_requires_login(driver):
    page = SocialPage(driver)
    page.go_to_repo(PUBLIC_OWNER, PUBLIC_REPO)

    if page.is_present(page.FORK_BUTTON, timeout=5):
        page.click(page.FORK_BUTTON)
        current_url = page.get_current_url()
        assert "login" in current_url or "join" in current_url or \
               PUBLIC_REPO not in current_url, \
            "Unauthenticated fork attempt should redirect to login or join"
