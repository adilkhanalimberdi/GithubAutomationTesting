import pytest

from conftest import TEST_USERNAME


# @pytest.mark.test
@pytest.mark.profile
def test_public_profile_page_loads(profile_page):
    profile_page.go_to_profile(TEST_USERNAME)

    assert TEST_USERNAME.lower() in profile_page.get_current_url().lower(), \
        "URL should contain the username"
    assert profile_page.is_present(profile_page.PROFILE_NAME), \
        "Profile name element should be visible on public profile"
    assert TEST_USERNAME.lower() in profile_page.get_title().lower() or \
           profile_page.is_present(profile_page.PROFILE_AVATAR), \
        "Profile page should show username or avatar"
