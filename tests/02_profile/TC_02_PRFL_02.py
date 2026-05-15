import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_update_bio(profile_page):
    new_bio = "Automation tester | Selenium + Pytest"
    profile_page.update_bio(new_bio)

    assert profile_page.is_save_successful(), \
        "Success flash should appear after saving bio"

    profile_page.go_to_settings()
    assert new_bio in profile_page.get_attribute(profile_page.BIO_INPUT, "value"), \
        "Updated bio should persist in settings input"
