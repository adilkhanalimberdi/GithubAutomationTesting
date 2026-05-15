from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class CopilotPage(BasePage):
    CHAT_INPUT = (By.ID, "copilot-chat-textarea")
    CHAT_LOADING = (By.CSS_SELECTOR, ".loading-indicator, [data-testid='copilot-thinking']")
    CHAT_RESPONSE = (By.CSS_SELECTOR, ".copilot-message, [data-testid='copilot-response'], .markdown-body")
    CHAT_ERROR_BANNER = (By.CSS_SELECTOR, "div[data-component='Banner.Icon'] svg.octicon-alert")

    CHAT_SEND_BTN = (By.CSS_SELECTOR, "svg.octicon-paper-airplane")
    SAVE_SETTINGS_BTN = (By.CSS_SELECTOR, "button[type='submit'][aria-label*='Save'], button.btn-primary")

    def go_to_copilot_chat(self):
        super().open("/copilot")

    def go_to_copilot_settings(self):
        super().open("/settings/copilot")

    def send_message(self, message):
        self.go_to_copilot_chat()
        chat_input = self.find_element_clickable(self.CHAT_INPUT)
        chat_input.click()
        chat_input.send_keys(message)
        chat_input.send_keys(Keys.RETURN)

    def send_empty_message(self):
        self.go_to_copilot_chat()
        chat_input = self.find_element_clickable(self.CHAT_INPUT)
        chat_input.click()
        self.click(self.CHAT_SEND_BTN)

    def start_new_conversation(self):
        self.go_to_copilot_chat()

    def wait_for_response(self, timeout=10):
        self.find_element_disappear(self.CHAT_LOADING, timeout)

    def has_response(self):
        return self.is_visible(self.CHAT_RESPONSE)

    def get_latest_response_text(self):
        responses = self.find_all_elements(self.CHAT_RESPONSE)
        return responses[-1].text.strip() if responses else ""

    def is_settings_page_loaded(self):
        return self.is_present(self.SAVE_SETTINGS_BTN)
