import config
from locators import LoginLocators as L
from pages.site_page import SitePage


class LoginPage(SitePage):
    PATH = "/login"

    def load(self):
        self.open()
        self.find(L.PASSWORD)
        return self

    def login(self, username="", password=""):
        if username:
            self.enter_text(L.USERNAME, username)
        if password:
            self.enter_text(L.PASSWORD, password)
        self.click(L.SUBMIT)

    def login_ok(self, acct):
        from pages.home_page import HomePage
        self.login(acct.username, acct.password)
        self.wait_path_not("/login")
        return HomePage(self.driver)

    def login_as(self, acct):
        """Đăng nhập bất kỳ vai trò (admin/staff chuyển sang /admin, khách về trang chủ)."""
        self.login(acct.username, acct.password)
        self.wait_path_not("/login")
        return self

    def reset_session(self):
        """Đăng xuất bằng cách xóa phiên trong localStorage rồi mở lại trang đăng nhập."""
        self.driver.get(config.BASE_URL + "/")
        self.driver.execute_script("window.localStorage.removeItem(arguments[0]);", config.STORAGE_KEY_USER)
        return self.load()

    def switch_user(self, acct):
        """Đổi tài khoản TRONG CÙNG trình duyệt (dữ liệu web nằm trong localStorage nên không dùng 2 trình duyệt)."""
        return self.reset_session().login_as(acct)

    def login_as_admin(self):
        self.login(config.ADMIN_USER, config.ADMIN_PASS)
        self.wait.until(lambda d: "/admin" in self.path())
        return self

    def still_on_login(self):
        return self.path() == "/login"

    def error_shown(self):
        return self.has_any_text(config.ERROR_WORDS)

    def locked_shown(self):
        return self.has_any_text(config.LOCKED_WORDS)
