from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class FilePage(BasePage):
    FILE_NAME_INPUT = (By.CSS_SELECTOR, "input[aria-label='File name']")
    EDITOR_AREA = (By.XPATH, "//div[contains(@class, 'cm-content') and @role='textbox']")
    COMMIT_BUTTON = (By.XPATH, "//button[@data-component='Button'][contains(., 'Commit changes')]")
    # CONFIRM_COMMIT_BUTTON = (By.CSS_SELECTOR, "button[data-testid='confirm-commit-button']")
    MORE_ACTIONS_BUTTON = (By.CSS_SELECTOR, "button[data-testid='more-file-actions-button-nav-menu-wide']")
    COMMIT_MSG_INPUT = (By.ID, "commit-message-input")
    DELETE_FILE_BUTTON = (By.XPATH, "//span[contains(text(), 'Delete file')]")
    LATEST_COMMIT_MSG = (By.CSS_SELECTOR, "[data-testid='commit-row-item']:first-of-type h4 a")
    LOADING_SPINNER = (By.CSS_SELECTOR, ".prc-Spinner-SpinnerAnimation-tutJZ")
    COMMIT_ERROR_MSG = (By.XPATH, "//div[contains(text(), 'There was an error committing your changes:')]")

    def go_to_new_file(self, username, repo_name, branch_name="main"):
        super().open(f"/{username}/{repo_name}/new/{branch_name}")

    def go_to_file(self, username, repo_name, branch_name, filepath):
        super().open(f"/{username}/{repo_name}/blob/{branch_name}/{filepath}")

    def go_to_edit_file(self, username, repo_name, branch_name, filename):
        super().open(f"/{username}/{repo_name}/edit/{branch_name}/{filename}")

    def create_file(self, username, repo_name, filename, content, commit_message, branch_name="main"):
        self.go_to_new_file(username, repo_name, branch_name)
        self.find_element_disappear(self.LOADING_SPINNER, timeout=5)
        self.find_element(self.FILE_NAME_INPUT)
        self.type(self.FILE_NAME_INPUT, filename)
        editor = self.find_element_clickable(self.EDITOR_AREA)
        editor.send_keys(Keys.CONTROL + "a")
        editor.send_keys(content)
        self._fill_commit_and_submit(commit_message, "tree")

    def edit_file(self, username, repo_name, filename, content, commit_message, branch_name="main"):
        self.go_to_edit_file(username, repo_name, branch_name, filename)
        editor = self.find_element_clickable(self.EDITOR_AREA)
        editor.send_keys(Keys.CONTROL + "a")
        editor.send_keys(content)
        self._fill_commit_and_submit(commit_message, "blob")

    def delete_file(self, username, repo_name, filename, commit_message, branch_name="main"):
        self.go_to_file(username, repo_name, branch_name, filename)
        self.click(self.MORE_ACTIONS_BUTTON)
        self.click(self.DELETE_FILE_BUTTON)
        self._fill_commit_and_submit(commit_message, "tree")

    def _fill_commit_and_submit(self, commit_message, where_should_go_after):
        self.click(self.COMMIT_BUTTON)
        self.type(self.COMMIT_MSG_INPUT, commit_message)
        self.click(self.COMMIT_BUTTON)
        if self.find_element(self.COMMIT_ERROR_MSG):
            return
        self.wait_for_url_contains(where_should_go_after)

    def get_latest_commit_message(self, owner, repo):
        self.open(f"/{owner}/{repo}/commits/main")
        return self.get_text(self.LATEST_COMMIT_MSG)

    def file_exists(self, owner, repo, branch, filepath):
        self.go_to_file(owner, repo, branch, filepath)
        return "File not found" not in self.get_title()

    def file_dont_exists(self, owner, repo, branch, filepath):
        self.go_to_file(owner, repo, branch, filepath)
        return "File not found" in self.get_title()