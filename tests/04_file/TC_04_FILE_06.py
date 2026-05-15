import pytest
from conftest import USERNAME, FILE_MANAGEMENT_TEST_BRANCH, FILE_MANAGEMENT_TEST_REPO


# @pytest.mark.test
@pytest.mark.file
def test_access_nonexistent_file_returns_404(file_page):
    fake_file = "this-file-does-not-exist-xyz.txt"

    file_page.go_to_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, fake_file)

    assert file_page.file_dont_exists(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, fake_file), \
        "Non-existent file should return 404"
    assert (
            "404" in file_page.get_title() or
            "not found" in file_page.driver.page_source.lower()
    ), "GitHub should display a 'not found' message for missing files"
