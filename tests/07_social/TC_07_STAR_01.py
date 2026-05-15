import pytest
from conftest import USERNAME, PUBLIC_OWNER, PUBLIC_REPO


# @pytest.mark.test
@pytest.mark.social
def test_star_a_public_repo(social_page):
    social_page.go_to_repo(PUBLIC_OWNER, PUBLIC_REPO)
    if social_page.is_repo_starred(PUBLIC_OWNER, PUBLIC_REPO):
        social_page.unstar_repo(PUBLIC_OWNER, PUBLIC_REPO)

    social_page.star_repo(PUBLIC_OWNER, PUBLIC_REPO)

    assert social_page.is_repo_starred(PUBLIC_OWNER, PUBLIC_REPO), \
        "Unstar button should be visible after starring — confirming star was applied"
    assert social_page.is_in_starred_list(USERNAME, f"{PUBLIC_OWNER}/{PUBLIC_REPO}"), \
        "Starred repo should appear in the user's starred list"
