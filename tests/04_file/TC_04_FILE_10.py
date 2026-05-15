import pytest
from conftest import USERNAME, TS, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH


# @pytest.mark.test
@pytest.mark.file
def test_commit_message_at_72_characters(file_page):
    filename = ("Aa" * 500) + TS[-5:]

    assert len(filename) > 1000,\
        f"File content should be {len(filename)}"

    file_page.create_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, "very long file name", "commit")

    assert file_page.file_dont_exists(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, filename), \
        "File should not exist"
