import re
from urllib.parse import unquote_plus

from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.common.by import By

import config
from locators import SearchLocators as S
from pages.site_page import SitePage


class SearchPage(SitePage):
    PATH = "/search"

    def titles(self):
        try:
            return [e.text.strip() for e in self.driver.find_elements(*S.CARD_TITLES) if e.text.strip()]
        except StaleElementReferenceException:
            return []

    def wait_has_results(self):
        self.wait.until(lambda d: len(self.titles()) > 0)
        return self

    def wait_titles_contain(self, keyword):
        self.wait.until(lambda d: any(keyword.lower() in t.lower() for t in self.titles()))
        return self.titles()

    def url_has(self, text):
        return text.lower() in unquote_plus(self.driver.current_url).lower()

    def no_result_shown(self):
        return self.has_any_text(config.NOT_FOUND_WORDS)

    def open_book(self, keyword):
        from pages.product_page import ProductPage
        for h3 in self.driver.find_elements(*S.CARD_TITLES):
            if keyword.lower() in h3.text.lower():
                link = h3.find_element(By.XPATH, "./ancestor::div[a[contains(@href,'/product/')]][1]/a")
                self.driver.execute_script("arguments[0].click();", link)
                self.wait.until(lambda d: "/product/" in d.current_url)
                return ProductPage(self.driver)
        raise ValueError(f"Không có sách chứa '{keyword}' trong kết quả")

    def remove_category_tag(self):
        self.click(S.TAG_CATEGORY_REMOVE)
        return self

    def card_prices(self):
        out = []
        for c in self.driver.find_elements(*S.CARDS):
            m = re.search(r"([\d][\d\.,]*)\s*₫", c.text)
            if m:
                out.append(int(re.sub(r"[^\d]", "", m.group(1))))
        return out

    def out_of_stock_badge_visible(self):
        return self.is_visible(S.OUT_OF_STOCK_BADGE, 5)
