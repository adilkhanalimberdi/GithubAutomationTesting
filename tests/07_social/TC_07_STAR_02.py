import pytest
from conftest import PUBLIC_OWNER, PUBLIC_REPO, USERNAME


# @pytest.mark.test
@pytest.mark.social
def test_unstar_a_repo(social_page):
    if not social_page.is_repo_starred(PUBLIC_OWNER, PUBLIC_REPO):
        social_page.star_repo(PUBLIC_OWNER, PUBLIC_REPO)

    social_page.unstar_repo(PUBLIC_OWNER, PUBLIC_REPO)

    assert not social_page.is_repo_starred(PUBLIC_OWNER, PUBLIC_REPO), \
        "Star button should be visible (not Unstar) after unstarring"
    assert not social_page.is_in_starred_list(USERNAME, f"{PUBLIC_OWNER}/{PUBLIC_REPO}"), \
        "Unstarred repo should no longer appear in the user's starred list"
