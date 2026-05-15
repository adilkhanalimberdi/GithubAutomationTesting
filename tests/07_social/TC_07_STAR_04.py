import pytest
from conftest import TARGET_USER


# @pytest.mark.test
@pytest.mark.social
def test_follow_and_unfollow_a_user(social_page):
    if not social_page.is_following(TARGET_USER):
        social_page.follow_user(TARGET_USER)
    assert social_page.is_following(TARGET_USER), \
        "Unfollow button should be visible after following a user"

    social_page.unfollow_user(TARGET_USER)
    assert not social_page.is_following(TARGET_USER), \
        "Follow button should be visible after unfollowing the user"
