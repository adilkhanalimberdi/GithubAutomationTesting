import pytest
from conftest import PUBLIC_OWNER, PUBLIC_REPO
from pages import SocialPage


# @pytest.mark.test
@pytest.mark.social
def test_star_requires_login(driver):
    page = SocialPage(driver)
    page.go_to_repo(PUBLIC_OWNER, PUBLIC_REPO)

    if page.is_present(page.STAR_BUTTON, timeout=5):
        page.click(page.STAR_BUTTON)
        current_url = page.get_current_url()
        assert "login" in current_url or "join" in current_url or \
               "session" in current_url, \
            "Unauthenticated star attempt should redirect to login"
    else:
        assert not page.is_present(page.UNSTAR_BUTTON, timeout=3), \
            "Unstar button should never be visible to unauthenticated users"
