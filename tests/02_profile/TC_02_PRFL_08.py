import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_nonexistent_user_profile_returns_404(profile_page):
    fake_username = "this-user-absolutely-does-not-exist-xyz-99999"
    profile_page.go_to_profile(fake_username)

    assert (
            "Page nof found" in profile_page.get_title() or
            "not found" in profile_page.driver.page_source.lower()
    ), "Non-existent profile should return a 404 page"
    assert not profile_page.is_present(profile_page.PROFILE_NAME, timeout=3), \
        "Profile name element should not appear on a 404 page"
