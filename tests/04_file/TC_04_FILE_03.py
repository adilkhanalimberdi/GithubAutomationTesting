import pytest
from conftest import USERNAME, FILE_MANAGEMENT_TEST_REPO, TS, FILE_MANAGEMENT_TEST_BRANCH


# @pytest.mark.test
@pytest.mark.file
def test_delete_file_via_ui(file_page):
    filename = f"to-delete-{TS}.txt"
    file_page.create_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, "delete me", f"Add {filename} for deletion test")

    file_page.delete_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, f"Delete {filename}", FILE_MANAGEMENT_TEST_BRANCH)

    assert file_page.file_dont_exists(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, filename), \
        f"File '{filename}' should not exist after deletion"