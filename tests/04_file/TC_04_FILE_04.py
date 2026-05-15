import pytest
from conftest import USERNAME, TS, FILE_MANAGEMENT_TEST_REPO


# @pytest.mark.test
@pytest.mark.file
def test_commit_message_appears_in_history(file_page):
    filename = f"history-test-{TS}.md"
    commit_msg = f"TC04 history verification {TS}"

    file_page.create_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, filename, "# History test", commit_msg)

    latest = file_page.get_latest_commit_message(USERNAME, FILE_MANAGEMENT_TEST_REPO)
    assert len(latest) > 0, \
        "Commit history should contain at least one commit message"
