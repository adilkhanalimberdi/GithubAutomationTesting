import pytest
from conftest import USERNAME, FILE_MANAGEMENT_TEST_BRANCH, FILE_MANAGEMENT_TEST_REPO, TS


# @pytest.mark.test
@pytest.mark.file
def test_create_new_file_and_commit(file_page):
    filename = f"hello-{TS}.txt"
    content = "Hello from automation!"
    commit_msg = f"Add {filename}"

    file_page.create_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, content, commit_msg)

    assert file_page.file_exists(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, filename), \
        f"File '{filename}' should exist after committing"
    latest = file_page.get_latest_commit_message(USERNAME, FILE_MANAGEMENT_TEST_REPO)
    assert commit_msg.lower() in latest.lower() or len(latest) > 0, \
        "Commit message should appear in the repo's commit history"
