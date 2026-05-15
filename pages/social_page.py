from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SocialPage(BasePage):
    STAR_BUTTON = (By.CSS_SELECTOR, "button[data-aria-prefix*='Star this repository']")
    UNSTAR_BUTTON = (By.CSS_SELECTOR, "button[data-aria-prefix*='click to unstar']")
    FOLLOW_BUTTON = (By.CSS_SELECTOR, "input[value='Follow']")
    UNFOLLOW_BUTTON = (By.CSS_SELECTOR, "input[value='Unfollow']")
    FORK_BUTTON = (By.XPATH, "//button[contains(.,'Fork')] | //a[contains(.,'Fork')]")
    FORK_CONFIRM_BTN = (By.XPATH, "//span[contains(text(), 'Create fork')]")
    FOLLOWING_COUNT = (By.XPATH, "//a[contains(@href,'/following')]//span")

    def go_to_repo(self, username, repo_name):
        super().open(f"/{username}/{repo_name}")

    def go_to_user_profile(self, username):
        super().open(f"/{username}")

    def star_repo(self, username, repo_name):
        self.go_to_repo(username, repo_name)
        self.click(self.STAR_BUTTON)

    def unstar_repo(self, username, repo_name):
        self.go_to_repo(username, repo_name)
        self.click(self.UNSTAR_BUTTON)

    def follow_user(self, username):
        self.go_to_user_profile(username)
        self.click(self.FOLLOW_BUTTON)
        self.find_element_clickable(self.UNFOLLOW_BUTTON)

    def unfollow_user(self, username):
        self.go_to_user_profile(username)
        self.click(self.UNFOLLOW_BUTTON)
        self.find_element_clickable(self.FOLLOW_BUTTON)

    def fork_repo(self, owner, repo):
        self.go_to_repo(owner, repo)
        self.click(self.FORK_BUTTON)
        if self.is_visible(self.FORK_CONFIRM_BTN, timeout=5):
            self.click(self.FORK_CONFIRM_BTN)


    def go_to_starred_repos(self, username):
        self.open(f"/{username}?tab=stars")

    def is_repo_starred(self, owner, repo):
        self.go_to_repo(owner, repo)
        return self.is_visible(self.UNSTAR_BUTTON, timeout=5)

    def is_following(self, username):
        self.go_to_user_profile(username)
        return self.is_visible(self.UNFOLLOW_BUTTON, timeout=5)

    def is_in_starred_list(self, username, repo_full_name):
        self.go_to_starred_repos(username)
        return repo_full_name.lower() in self.driver.page_source.lower()