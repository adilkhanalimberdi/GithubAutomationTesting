import pytest


# @pytest.mark.test
@pytest.mark.social
def test_follow_nonexistent_user(social_page):
    social_page.go_to_user_profile("this-user-does-not-exist-xyz-00000")

    assert (
            "Page not found" in social_page.get_title() or
            "not found" in social_page.driver.page_source.lower()
    ), "Non-existent user profile should return a 404"
    assert not social_page.is_present(social_page.FOLLOW_BUTTON, timeout=3), \
        "Follow button should not exist on a 404 profile page"
