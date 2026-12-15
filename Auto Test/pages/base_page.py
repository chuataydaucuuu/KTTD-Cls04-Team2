from urllib.parse import urlparse

from selenium.common.exceptions import (ElementClickInterceptedException,
                                        StaleElementReferenceException,
                                        TimeoutException)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config


class BasePage:
    """Hàm Selenium dùng chung. Mọi thao tác đều chờ bằng WebDriverWait."""
    PATH = ""

    def __init__(self, driver, timeout=config.TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open(self, path=None):
        self.driver.get(config.BASE_URL + (self.PATH if path is None else path))
        return self

    def find(self, locator):
        return self.wait.until(EC.visibility_of_element_located(locator))

    def click(self, locator):
        el = self.wait.until(EC.element_to_be_clickable(locator))
        try:
            el.click()
        except (ElementClickInterceptedException, StaleElementReferenceException):
            self.driver.execute_script("arguments[0].click();", self.find(locator))

    def enter_text(self, locator, text):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def count(self, locator):
        return len(self.driver.find_elements(*locator))

    def is_visible(self, locator, timeout=3):
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    # ---- văn bản / URL / localStorage ----
    def body_text(self):
        try:
            return self.driver.find_element(By.TAG_NAME, "body").text.lower()
        except StaleElementReferenceException:
            return ""

    def has_any_text(self, words, timeout=5):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: any(w.lower() in self.body_text() for w in words))
            return True
        except TimeoutException:
            return False

    def path(self):
        return urlparse(self.driver.current_url).path

    def wait_path(self, path):
        return self.wait.until(lambda d: urlparse(d.current_url).path == path)

    def wait_path_not(self, path):
        return self.wait.until(lambda d: urlparse(d.current_url).path != path)

    def local_storage(self, key):
        return self.driver.execute_script("return window.localStorage.getItem(arguments[0]);", key)

    def js_click(self, locator):
        self.driver.execute_script("arguments[0].click();", self.find(locator))

    def select_text(self, locator, *words):
        """Chọn option của <select> có chữ chứa một trong các từ."""
        from selenium.webdriver.support.ui import Select
        sel = Select(self.find(locator))
        for i, opt in enumerate(sel.options):
            if any(w.lower() in opt.text.lower() for w in words):
                sel.select_by_index(i)          # theo vị trí: chữ option có thể bị CSS uppercase
                return opt.text
        raise ValueError(f"Không có option chứa {words}")

    def overflow_x(self):
        return self.driver.execute_script(
            "return document.documentElement.scrollWidth - window.innerWidth;")

    def money_after(self, *labels):
        """Đọc số tiền đứng sau nhãn (VD 'Tạm tính') trên trang, trả về int hoặc None."""
        import re
        text = self.driver.find_element(By.TAG_NAME, "body").text.lower()
        for lb in labels:
            m = re.search(re.escape(lb.lower()) + r"[^\d]{0,25}([\d][\d\.,]*)", text)
            if m:
                return int(re.sub(r"[^\d]", "", m.group(1)))
        return None

    def click_present(self, locator):
        """Click bằng JS vào phần tử có trong DOM (radio/checkbox bị che bởi giao diện tùy biến)."""
        el = self.wait.until(lambda d: d.find_elements(*locator))[0]
        self.driver.execute_script("arguments[0].click();", el)
