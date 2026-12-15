from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select

import config
from locators import HeaderLocators as H
from pages.base_page import BasePage


class SitePage(BasePage):
    """Header dùng chung: tìm kiếm, bộ lọc nâng cao, giỏ hàng, đăng xuất."""

    def search(self, keyword):
        from pages.search_page import SearchPage
        box = self.find(H.SEARCH_INPUT)
        box.clear()
        box.send_keys(keyword, Keys.ENTER)
        self.wait.until(lambda d: "/search" in d.current_url)
        return SearchPage(self.driver)

    def open_filter_panel(self):
        self.click(H.FILTER_BTN)
        self.find(H.APPLY_FILTER)
        return self

    def apply_filters(self, category_index=None, min_price=None, max_price=None, keyword=None):
        from pages.search_page import SearchPage
        if keyword:
            self.enter_text(H.SEARCH_INPUT, keyword)
        self.open_filter_panel()
        if category_index is not None:
            Select(self.find(H.FILTER_CATEGORY)).select_by_index(category_index)
        if min_price is not None:
            self.enter_text(H.PRICE_MIN, str(min_price))
        if max_price is not None:
            self.enter_text(H.PRICE_MAX, str(max_price))
        self.click(H.APPLY_FILTER)
        self.wait.until(lambda d: "/search" in d.current_url)
        return SearchPage(self.driver)

    def go_to_cart(self):
        from pages.cart_page import CartPage
        self.click(H.CART_LINK)
        self.wait_path("/cart")
        return CartPage(self.driver)

    def is_logged_in(self):
        return self.local_storage(config.STORAGE_KEY_USER) is not None

    def logout(self):
        self.click(H.LOGOUT)
        self.wait.until(lambda d: not self.is_logged_in())
        return self
