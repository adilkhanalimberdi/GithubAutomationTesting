import pytest


# @pytest.mark.test
@pytest.mark.profile
def test_upload_invalid_avatar_format(profile_page, tmp_path):
    fake_file = tmp_path / "avatar.txt"
    fake_file.parent.mkdir(parents=True, exist_ok=True)
    fake_file.write_text("this is not an image")

    profile_page.update_avatar(str(fake_file))

    assert not profile_page.is_visible(profile_page.SUCCESS_FLASH, timeout=5), \
        "Success flash should NOT appear for an invalid avatar file type"
