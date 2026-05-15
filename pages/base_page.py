from selenium.common import TimeoutException
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    BASE_URL = "https://github.com"

    def __init__(self, driver):
        self.driver = driver

    def open(self, path=""):
        self.driver.get(f"{self.BASE_URL}{path}")

    def get_current_url(self):
        return self.driver.current_url

    def get_title(self):
        return self.driver.title

    def find_element(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator),
            message = f"element located at {locator} not found"
        )

    def find_all_elements(self, locator, timeout=10):
        WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator),
            message = f"element located at {locator} not found"
        )
        return self.driver.find_elements(*locator)

    def find_element_clickable(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator),
            message = f"clickable element located at {locator} not found"
        )

    def find_element_disappear(self, locator, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.invisibility_of_element_located(locator),
            message = f"element located at {locator} not found"
        )

    def click(self, locator):
        self.find_element_clickable(locator).click()

    def type(self, locator, text):
        el = self.find_element_clickable(locator)
        el.clear()
        el.send_keys(text)

    def get_text(self, locator):
        return self.find_element(locator).text

    def get_attribute(self, locator, attr):
        return self.find_element(locator).get_attribute(attr)

    def wait_for_url_contains(self, text, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(text),
            message=f"URL did not contain '{text}' after {timeout}s. Current URL: {self.driver.current_url}"
        )

    def is_visible(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False

    def is_present(self, locator, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.presence_of_element_located(locator),
            )
            return True
        except TimeoutException:
            return False