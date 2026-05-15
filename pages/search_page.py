import re

from selenium.webdriver import Keys
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class SearchPage(BasePage):
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[type='search'], input[name='q'], [data-testid='site-search-input']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, "button[type='submit'][aria-label*='Search']")

    RESULT_ITEMS = (By.CSS_SELECTOR, "div[data-testid='results-list']")
    RESULT_COUNT = (By.CSS_SELECTOR, "span[class*='desktopCountText']")

    def search(self, query):
        super().open(f"/search?q={query}")

    def search_repos(self, query):
        super().open(f"/search?q={query}&type=repositories")

    def search_users(self, query):
        super().open(f"/search?q={query}&type=users")

    def search_code(self, query, repo=None):
        if repo:
            self.open(f"/search?q={query}:{repo}&type=code")
        else:
            self.open(f"/search?q={query}&type=code")


    def search_with_navbar(self, query):
        super().open("/")
        search_bar = self.find_element_clickable(self.SEARCH_INPUT)
        search_bar.click()
        search_bar.send_keys(query)
        search_bar.send_keys(Keys.RETURN)

    def search_with_language(self, query, language):
        encoded_lang = language.replace(" ", "+")
        self.open(f"/search?q={query}&type=repositories&l={encoded_lang}")

    def get_result_count(self):
        try:
            raw_text = self.get_text(self.RESULT_COUNT)
            match = re.search(r"([\d,.]+)([km]?)", raw_text.lower())

            if not match:
                return 0

            number_str = match.group(1).replace(",", "")
            multiplier = match.group(2)

            count = float(number_str)

            if multiplier == 'k':
                count *= 1000
            elif multiplier == 'm':
                count *= 1000000

            return int(count)
        except Exception as e:
            print(e)
            return 0

    def has_results(self):
        return self.is_present(self.RESULT_ITEMS)
