import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_bio_exceeds_160_characters(profile_page):
    over_limit_bio = "X" * 161
    profile_page.go_to_settings()
    profile_page.type(profile_page.BIO_INPUT, over_limit_bio)

    actual_value = profile_page.get_attribute(profile_page.BIO_INPUT, 'value')
    if len(actual_value) <= 160:
        assert len(actual_value) <= 160, \
            "Bio should be capped at 160 characters by the input field"
    else:
        profile_page.click(profile_page.SAVE_BUTTON)
        assert profile_page.is_visible(profile_page.ERROR_FLASH, timeout=5), \
            "Saving a 161-char bio should produce a validation error"
