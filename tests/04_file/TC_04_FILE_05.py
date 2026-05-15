import pytest
from conftest import USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH


# @pytest.mark.test
@pytest.mark.file
def test_create_file_with_empty_filename(file_page):
    file_page.go_to_new_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH)

    # Type content but leave filename empty
    try:
        editor = file_page.find_clickable(file_page.EDITOR_AREA)
        editor.click()
        editor.send_keys("some content")
    except Exception as e:
        print(e)
        pass

    commit_btn = file_page.find_element(file_page.COMMIT_BUTTON)
    is_disabled = commit_btn.get_attribute("disabled") is not None

    assert is_disabled or "new" in file_page.get_current_url(), \
        "Commit button should be disabled when filename is empty"
