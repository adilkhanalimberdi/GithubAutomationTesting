import pytest
from conftest import USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH
from pages import FilePage


# @pytest.mark.test
@pytest.mark.file
def test_edit_file_without_auth_redirects(driver):
    page = FilePage(driver)
    page.go_to_edit_file(USERNAME, FILE_MANAGEMENT_TEST_REPO, FILE_MANAGEMENT_TEST_BRANCH, "README.md")

    current_url = page.get_current_url()
    assert "login" in current_url or "session" in current_url, \
        "Unauthenticated user should be redirected to login when accessing editor"
    assert not page.is_present(page.EDITOR_AREA, timeout=3), \
        "Editor area should not be visible to unauthenticated users"
