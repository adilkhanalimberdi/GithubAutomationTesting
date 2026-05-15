import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_bio_at_1_character(profile_page):
    profile_page.update_bio("Z")

    assert profile_page.is_save_successful(), \
        "A 1-character bio should save without errors"

    profile_page.go_to_settings()
    saved = profile_page.get_attribute(profile_page.BIO_INPUT, "value")
    assert saved.strip() == "Z", \
        f"Saved bio should be exactly 'Z', got '{saved}'"
