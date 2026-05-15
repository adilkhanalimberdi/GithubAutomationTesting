import pytest
from conftest import USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH


# @pytest.mark.test
@pytest.mark.file
def test_commit_with_empty_message(file_page):
    file_page.go_to_edit_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, "README.md")

    try:
        editor = file_page.find_clickable(file_page.EDITOR_AREA)
        editor.click()
        editor.send_keys(" test")
        msg_field = file_page.find_clickable(file_page.COMMIT_MSG_SUMMARY)
        msg_field.clear()
    except Exception as e:
        print(e)
        pass

    commit_btn = file_page.find(file_page.COMMIT_DIRECT_BTN)
    assert commit_btn is not None, \
        "Commit button should still exist even with empty message field"
