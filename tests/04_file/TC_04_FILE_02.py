import pytest
from conftest import USERNAME, TS, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH


# @pytest.mark.test
@pytest.mark.file
def test_edit_existing_file_and_commit(file_page):
    filename = "README.md"
    new_content = "# Updated by automation\nThis file was edited."
    commit_msg = f"Update README via automation {TS}"

    file_page.edit_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, new_content, commit_msg, FILE_MANAGEMENT_TEST_BRANCH)

    assert file_page.file_exists(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, filename), \
        "README.md should still exist after editing"
    latest = file_page.get_latest_commit_message(USERNAME, FILE_MANAGEMENT_TEST_REPO)
    assert len(latest) > 0, \
        "A commit should be recorded after editing the file"
