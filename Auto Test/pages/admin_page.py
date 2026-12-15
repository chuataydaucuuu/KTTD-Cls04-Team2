import re

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait

from locators import AdminLocators as A
from pages.site_page import SitePage


class AdminPage(SitePage):
    """Khung chung của trang quản trị: bảng, modal, phân trang, thông báo."""
    PATH = "/admin"

    def load(self):
        self.open()
        return self

    # ---- bảng ----
    def rows(self):
        return self.driver.find_elements(*A.ROWS)

    def row_texts(self):
        try:
            return [r.text for r in self.rows()]
        except Exception:
            return []

    def _wait_rows(self, predicate, timeout):
        try:
            WebDriverWait(self.driver, timeout).until(lambda d: predicate(self.row_texts()))
            return True
        except TimeoutException:
            return False

    def has_row(self, text, timeout=10):
        return self._wait_rows(lambda ts: any(text.lower() in t.lower() for t in ts), timeout)

    def row_gone(self, text, timeout=10):
        return self._wait_rows(lambda ts: not any(text.lower() in t.lower() for t in ts), timeout)

    def row_text(self, text):
        return next((t for t in self.row_texts() if text.lower() in t.lower()), "")

    def goto_row_page(self, text):
        """Trang không có ô tìm kiếm (danh mục): duyệt từng trang cho tới khi thấy dòng."""
        if self.has_row(text, 2):
            return True
        n = len(self.driver.find_elements(By.XPATH, "//button[number(normalize-space(.))=normalize-space(.)]"))
        for page in range(1, n + 1):
            els = self.driver.find_elements(By.XPATH, f"//button[normalize-space(.)='{page}']")
            if els:
                self.driver.execute_script("arguments[0].click();", els[0])
                if self.has_row(text, 2):
                    return True
        return False

    def go_page(self, number):
        self.click((By.XPATH, f"//button[normalize-space(.)='{number}']"))
        return self

    def prices_in_rows(self):
        out = []
        for t in self.row_texts():
            m = re.search(r"([\d][\d\.,]*)\s*₫", t)
            if m:
                out.append(int(re.sub(r"[^\d]", "", m.group(1))))
        return out

    # ---- modal ----
    def modal_visible(self, timeout=4):
        return self.is_visible(A.MODAL, timeout)

    def modal_gone(self, timeout=8):
        try:
            WebDriverWait(self.driver, timeout).until(
                lambda d: not d.find_elements(*A.MODAL) or not d.find_element(*A.MODAL).is_displayed())
            return True
        except TimeoutException:
            return False

    def submit_modal(self):
        self.click(A.MODAL_SUBMIT)
        return self

    def confirm_delete(self):
        self.click(A.CONFIRM_DELETE)
        return self

    def toast_has(self, *words, timeout=6):
        return self.has_any_text(list(words), timeout)

    def select_option(self, locator, *words):
        return self.select_text(locator, *words)

    def select_index(self, locator, index):
        Select(self.find(locator)).select_by_index(index)
        return self
