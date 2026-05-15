from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_FIELD = (By.ID, 'login_field')
    PASSWORD_FIELD = (By.ID, 'password')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'input[type="submit"]')

    REG_EMAIL = (By.ID, "email")
    REG_PASSWORD = PASSWORD_FIELD
    REG_USERNAME = (By.ID, "login")
    REG_BUTTON = (By.CSS_SELECTOR, "button[data-target*='SignupButton']")

    AVATAR_MENU = (By.XPATH, "//button[.//img[@data-testid='github-avatar']]")
    SIGN_IN_LINK = (By.CSS_SELECTOR, "a[href='/login']")
    SIGN_OUT_LINK = (By.CSS_SELECTOR, "a[href='/logout']")
    SIGN_OUT_CONFIRM = (By.XPATH, "//input[@type='submit' and @value='Sign out']")

    ERROR_MSG = (By.CSS_SELECTOR, ".flash-error")

    ALERT_SVG = (By.CSS_SELECTOR, "p:has(svg.octicon-alert-fill)")

    def open(self, path="/login"):
        super().open(path)

    def go_to_login(self):
        self.open()

    def go_to_register(self):
        super().open("/signup")

    def enter_credentials(self, username, password):
        self.enter_username(username)
        self.enter_password(password)

    def enter_username(self, username):
        self.type(self.USERNAME_FIELD, username)

    def enter_password(self, password):
        self.type(self.PASSWORD_FIELD, password)

    def click_login(self):
        self.click(self.SUBMIT_BUTTON)

    def login(self, username, password):
        self.open()
        self.enter_credentials(username, password)
        self.click_login()

    def logout(self):
        self.click(self.AVATAR_MENU)
        self.click(self.SIGN_OUT_LINK)
        self.click(self.SIGN_OUT_CONFIRM)

    def is_logged_in(self):
        return self.is_present(self.AVATAR_MENU)

    def is_logged_out(self):
        return self.is_present(self.SIGN_IN_LINK)