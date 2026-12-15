from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from locators import AdminLocators as A, row, row_btn
from pages.admin_page import AdminPage


class DashboardPage(AdminPage):
    PATH = "/admin"
    STAT_TITLES = ("tổng doanh thu", "đơn hàng thành công", "tổng số sách", "tổng người dùng")

    def shows_stats(self):
        text = self.body_text()
        return all(t in text for t in self.STAT_TITLES)

    def chart_visible(self):
        return self.is_visible(A.CHART_TITLE, 5) and self.count(A.CHART_BARS) >= 1


class AdminProductsPage(AdminPage):
    PATH = "/admin/products"

    def search_name(self, text):
        self.enter_text(A.P_SEARCH, text)
        return self

    def open_add(self):
        self.click(A.P_ADD)
        self.find(A.P_NAME)
        return self

    def fill(self, name=None, price=None, stock=None, author=None):
        for loc, val in ((A.P_NAME, name), (A.P_AUTHOR, author), (A.P_PRICE, price), (A.P_STOCK, stock)):
            if val is not None:
                self.enter_text(loc, str(val))
        return self

    def tick_first_category(self):
        self.click_present(A.P_CATEGORY_TICK)
        return self

    def add_product(self, name, price, stock, author="Tac gia Test"):
        self.open_add().fill(name, price, stock, author).tick_first_category().submit_modal()
        return self

    def edit_product(self, old_name, name=None, price=None, stock=None):
        self.click(row_btn(old_name, "Sửa sản phẩm"))
        self.find(A.P_NAME)
        self.fill(name, price, stock)
        self.submit_modal()
        return self

    def delete_product(self, name):
        self.click(row_btn(name, "Xóa sản phẩm"))
        return self.confirm_delete()

    def sort_price_asc(self):
        self.select_text(A.P_SORT, "Thấp đến cao")
        return self

    def sort_price_desc(self):
        self.select_text(A.P_SORT, "Cao đến thấp")
        return self

    def filter_first_category(self):
        self.select_index(A.P_CATEGORY_FILTER, 1)
        return self

    def next_page(self):
        self.click(A.NEXT_PAGE)
        return self


class AdminCategoriesPage(AdminPage):
    PATH = "/admin/categories"

    def add_category(self, name):
        self.click(A.C_ADD)
        if name:
            self.enter_text(A.C_NAME, name)
        else:
            self.find(A.C_NAME)
        return self.submit_modal()

    def rename(self, old, new):
        self.goto_row_page(old)
        self.click(row_btn(old, "Sửa danh mục"))
        self.enter_text(A.C_NAME, new)
        return self.submit_modal()

    def delete_category(self, name):
        self.goto_row_page(name)
        self.click(row_btn(name, "Xóa danh mục"))
        return self.confirm_delete()


class AdminUsersPage(AdminPage):
    PATH = "/admin/users"
    ROLE_TEXT = {"user": "(User)", "staff": "(Staff)", "admin": "(Admin)"}

    def search_user(self, text):
        self.enter_text(A.U_SEARCH, text)
        return self

    def open_add(self):
        self.click(A.U_ADD)
        self.find(A.U_USERNAME)
        return self

    def add_user(self, acct, role="user"):
        self.open_add()
        self.enter_text(A.U_USERNAME, acct.username)
        self.select_text(A.U_ROLE, self.ROLE_TEXT[role])
        self.enter_text(A.U_EMAIL, acct.email)
        self.enter_text(A.U_PASSWORD, acct.password)
        return self.submit_modal()

    def edit_email(self, username, new_email):
        self.click(row_btn(username, "Sửa tài khoản"))
        self.enter_text(A.U_EMAIL, new_email)
        return self.submit_modal()

    def filter_role(self, role):
        self.select_text(A.U_ROLE_FILTER, self.ROLE_TEXT[role])
        return self

    def lock_button(self, username):
        return (By.XPATH, f"{row(username)}//button[starts-with(@title,'Đang')]")

    def lock_title(self, username):
        return self.find(self.lock_button(username)).get_attribute("title")

    def is_locked(self, username):
        return "bị khóa" in self.lock_title(username)

    def toggle_lock(self, username):
        was = self.lock_title(username)
        self.click(self.lock_button(username))
        self.wait.until(lambda d: self.lock_title(username) != was)
        return self

    def lock_button_enabled(self, username):
        return self.find(self.lock_button(username)).is_enabled()


class AdminOrdersPage(AdminPage):
    PATH = "/admin/orders"

    def find_order(self, name):
        self.enter_text(A.O_SEARCH, name)
        return self.has_row(name)

    def _status_select(self, name):
        return Select(self.find((By.XPATH, f"{row(name)}//select")))

    def status_of(self, name):
        """Trạng thái hiện tại = option đang được chọn trong ô <select> của dòng (không phải cả danh sách option)."""
        return self._status_select(name).first_selected_option.text.lower()

    def all_statuses(self):
        return [Select(s).first_selected_option.text.lower()
                for s in self.driver.find_elements(By.XPATH, "//tbody/tr//select")]

    def option_enabled(self, name, status):
        for opt in self._status_select(name).options:
            if status.lower() in opt.text.lower():
                return opt.is_enabled()
        raise ValueError(status)

    def open_detail(self, name):
        self.click(row_btn(name, "Xem chi tiết đơn hàng"))
        return self

    def set_status(self, name, status):
        """Đổi trạng thái bằng ô <select> của dòng, rồi bấm 'Đồng ý cập nhật'."""
        sel = (By.XPATH, f"{row(name)}//select")
        self.select_text(sel, status)
        self.click(A.O_CONFIRM_CHANGE)
        return self

    def try_set_status(self, name, status):
        """Chọn trạng thái nhưng KHÔNG bấm xác nhận (để kiểm tra bị chặn)."""
        sel = (By.XPATH, f"{row(name)}//select")
        self.select_text(sel, status)
        return self

    def cancel(self, name, reason=None):
        sel = (By.XPATH, f"{row(name)}//select")
        self.select_text(sel, "Đã hủy")
        self.find(A.O_CANCEL_REASON)
        if reason:
            self.enter_text(A.O_CANCEL_REASON, reason)
        self.click(A.O_CANCEL_SUBMIT)
        return self


class AdminSettingsPage(AdminPage):
    """/admin/settings (Tên website) và /admin/interface (tiêu đề banner)."""

    def read(self, locator):
        return self.find(locator).get_attribute("value")

    def save(self, locator, value, save_btn):
        self.enter_text(locator, value)
        self.click(save_btn)
        return self
