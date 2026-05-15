import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_bio_at_exactly_160_characters(profile_page):
    exact_bio = "B" * 160
    profile_page.update_bio(exact_bio)

    assert profile_page.is_save_successful(), \
        "A 160-character bio should save successfully"

    profile_page.go_to_settings()
    saved = profile_page.get_attribute(profile_page.BIO_INPUT, "value")
    assert len(saved) == 160, \
        f"Saved bio should be exactly 160 chars, got {len(saved)}"
