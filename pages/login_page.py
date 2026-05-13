from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    USERNAME_FIELD = (By.ID, 'login_field')
    PASSWORD_FIELD = (By.ID, 'password')
    SUBMIT_BUTTON = (By.CSS_SELECTOR, 'input[type="submit"]')

    def open(self, path="login"):
        super().open(path)

    def enter_credentials(self, username, password):
        self.find_element_clickable(self.USERNAME_FIELD).send_keys(username)
        self.find_element_clickable(self.PASSWORD_FIELD).send_keys(password)

    def click_login(self):
        self.find_element_clickable(self.SUBMIT_BUTTON).click()