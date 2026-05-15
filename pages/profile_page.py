from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class ProfilePage(BasePage):
    PROFILE_NAME = (By.CSS_SELECTOR, "span[itemprop='name'], h1.vcard-names span.p-name")
    PROFILE_BIO = (By.CSS_SELECTOR, "div[data-bio-text], .p-note.user-profile-bio div")
    PROFILE_AVATAR = (By.CSS_SELECTOR, "img.avatar-user, img[alt*='Avatar']")

    SAVE_BUTTON = (By.XPATH, "//span[contains(text(), 'Update profile')]")
    NAME_INPUT = (By.ID, "user_display_name")
    BIO_INPUT = (By.ID, "user_profile_bio")
    EMAIL_INPUT = (By.ID, "user_profile_email")
    AVATAR_INPUT = (By.CSS_SELECTOR, "input[id='avatar_upload'], input[name='avatar'], input[type='file']")

    SUCCESS_FLASH = (By.XPATH, "//div[@role='alert' and contains(., 'Profile updated successfully')]")
    ERROR_FLASH = (By.CSS_SELECTOR, ".flash-error, [data-testid='flash-error']")

    def go_to_profile(self, username):
        super().open(f"/{username}")

    def go_to_settings(self):
        super().open("/settings/profile")

    def update_display_name(self, name):
        self.go_to_settings()
        self.type(self.NAME_INPUT, name)
        self.click(self.SAVE_BUTTON)

    def update_bio(self, bio):
        self.go_to_settings()
        self.type(self.BIO_INPUT, bio)
        self.click(self.SAVE_BUTTON)

    def update_email(self, email):
        self.go_to_settings()
        self.type(self.EMAIL_INPUT, email)
        self.click(self.SAVE_BUTTON)

    def update_avatar(self, file_path):
        self.go_to_settings()
        el = self.find_element(self.AVATAR_INPUT)
        el.send_keys(file_path)

    def get_profile_name(self):
        return self.get_text(self.NAME_INPUT)

    def get_profile_bio(self):
        return self.get_text(self.PROFILE_BIO)

    def is_save_successful(self):
        return self.is_visible(self.SUCCESS_FLASH)

    def is_save_success(self):
        return self.is_visible(self.SAVE_BUTTON)