from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class RepoPage(BasePage):
    REPO_NAME_INPUT = (By.ID, "repository-name-input")
    REPO_DESC_INPUT = (By.ID, "_r_d_")
    VISIBILITY_BUTTON = (By.XPATH, "//span[contains(text(), 'Public')]")
    PRIVATE_BUTTON = (By.XPATH, "//span[contains(text(), 'Private')]")
    README_CHECKBOX = (By.XPATH, "//span[contains(text(), 'Off')]")
    CREATE_REPO_BUTTON = (By.XPATH, "//span[contains(text(), 'Create repository')]")
    PUBLIC_BADGE = (By.XPATH, "//span[contains(text(), 'Public')]")
    PRIVATE_BADGE = (By.XPATH, "//span[contains(text(), 'Private')]")
    REPO_NAME_CHECKER = (By.ID, "//span[@id='RepoNameInput-message' and contains(., 'available')]")
    RENAME_BUTTON = (By.XPATH, "//button[contains(text(), 'Rename')]")
    RENAME_INPUT = (By.ID, "rename-field")
    ALREADY_EXISTS_ERROR = (By.XPATH, "//span[@id='RepoNameInput-message' and contains(., 'already exists')]")
    DELETE_BUTTON = (By.ID, "dialog-show-repo-delete-menu-dialog")
    DELETE_CONFIRM_BUTTON = (By.ID, "repo-delete-proceed-button")
    DELETE_VERIFICATION_INPUT = (By.ID, "verification_field")
    REPO_NAME_ERROR = (By.XPATH, "//span[contains(text(), 'Name cannot be more than 100 characters')]")
    TEMPLATE_REPO_INPUT = (By.ID, "template-feature")
    REPO_VALIDATION_MSG = (By.XPATH, "//span[contains(., 'can only contain ASCII letters')]")

    def go_to_all_repo(self, username):
        super().open(f"/{username}?tab=repositories")

    def go_to_new_repo(self):
        super().open("/new")

    def go_to_repo(self, username, repo_name):
        super().open(f"/{username}/{repo_name}")

    def go_to_repo_settings(self, username, repo_name):
        super().open(f"/{username}/{repo_name}/settings")

    def create_repo(self, name, description="", private=False, init_readme=True):
        self.go_to_new_repo()
        self.type(self.REPO_NAME_INPUT, name)
        if self.is_present(self.ALREADY_EXISTS_ERROR, timeout=3):
            return
        self.is_present(self.REPO_NAME_CHECKER)
        if description:
            self.type(self.REPO_DESC_INPUT, description)
        if private:
            self.click(self.VISIBILITY_BUTTON)
            self.click(self.PRIVATE_BUTTON)
        if init_readme:
            self.click(self.README_CHECKBOX)
        self.click(self.CREATE_REPO_BUTTON)
        self.wait_for_url_contains(name.lower())

    def rename_repo(self, username, old_name, new_name):
        self.go_to_repo_settings(username, old_name)
        self.type(self.RENAME_INPUT, new_name)
        self.click(self.TEMPLATE_REPO_INPUT)
        self.click(self.TEMPLATE_REPO_INPUT)
        self.click(self.RENAME_BUTTON)
        self.wait_for_url_contains(new_name.lower())

    def is_public(self):
        return self.is_present(self.PUBLIC_BADGE)

    def is_private(self):
        return self.is_present(self.PRIVATE_BADGE)

    def repo_exists(self, owner, repo_name):
        self.go_to_repo(owner, repo_name)
        return "Page not found" not in self.get_title() and repo_name.lower() in self.get_current_url().lower()
