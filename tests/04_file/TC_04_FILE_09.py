import pytest
from conftest import USERNAME, TS, FILE_MANAGEMENT_TEST_BRANCH, FILE_MANAGEMENT_TEST_REPO


# @pytest.mark.test
@pytest.mark.file
def test_create_file_with_1_byte_content(file_page):
    filename = f"one-byte-{TS}.txt"

    file_page.create_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, "X", f"Add 1-byte file {TS}")

    assert file_page.file_exists(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, filename), \
        "A 1-byte content file should be created and accessible"
