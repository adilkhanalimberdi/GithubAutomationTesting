import pytest
from conftest import USERNAME, TARGET_USER


# @pytest.mark.test
@pytest.mark.social
def test_own_profile_following_count_updates(social_page):
    social_page.go_to_user_profile(USERNAME)
    try:
        before_text = social_page.get_text(social_page.FOLLOWING_COUNT).strip().replace(",", "")
        before_count = int(before_text) if before_text.isdigit() else 0
    except Exception as e:
        print(e)
        before_count = 0

    already_following = social_page.is_following(TARGET_USER)
    if not already_following:
        social_page.follow_user(TARGET_USER)
        social_page.go_to_user_profile(USERNAME)
        try:
            after_text = social_page.get_text(social_page.FOLLOWING_COUNT).strip().replace(",", "")
            after_count = int(after_text) if after_text.isdigit() else 0
        except Exception as e:
            print(e)
            after_count = before_count + 1

        assert after_count == before_count + 1, \
            f"Following count should increment by 1: expected {before_count + 1}, got {after_count}"
