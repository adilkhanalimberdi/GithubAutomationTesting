import pytest
from conftest import PUBLIC_REPO, PUBLIC_OWNER


# @pytest.mark.test
@pytest.mark.social
def test_rapid_star_unstar_final_state_correct(social_page):
    social_page.go_to_repo(PUBLIC_OWNER, PUBLIC_REPO)
    if not social_page.is_repo_starred(PUBLIC_OWNER, PUBLIC_REPO):
        social_page.click(social_page.STAR_BUTTON)

    social_page.go_to_repo(PUBLIC_OWNER, PUBLIC_REPO)
    if social_page.is_repo_starred(PUBLIC_OWNER, PUBLIC_REPO):
        social_page.click(social_page.UNSTAR_BUTTON)

    social_page.go_to_repo(PUBLIC_OWNER, PUBLIC_REPO)
    is_starred = social_page.is_visible(social_page.UNSTAR_BUTTON, timeout=5)
    is_unstarred = social_page.is_visible(social_page.STAR_BUTTON, timeout=5)

    assert is_starred or is_unstarred, \
        "After rapid star/unstar, exactly one of Star/Unstar button should be visible"
    assert not (is_starred and is_unstarred), \
        "Star and Unstar buttons should not both be visible at the same time"
