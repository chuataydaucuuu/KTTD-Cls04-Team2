import config
from locators import RegisterLocators as L
from pages.site_page import SitePage


class RegisterPage(SitePage):
    PATH = "/register"

    def load(self):
        self.open()
        self.find(L.PASSWORD)
        return self

    def fill_account(self, acct, phone=None, password=None, confirm=None, username=None):
        self.enter_text(L.USERNAME, username or acct.username)
        self.enter_text(L.EMAIL, acct.email)
        self.enter_text(L.PHONE, phone or acct.phone)
        self.enter_text(L.PASSWORD, password or acct.password)
        self.enter_text(L.CONFIRM, confirm or password or acct.password)
        return self

    def submit(self):
        self.click(L.SUBMIT)
        return self

    def choose_otp_channel(self):
        """Bước 1 của hộp OTP: chọn gửi về Số điện thoại."""
        self.click(L.OTP_BY_PHONE)
        return self

    def otp_modal_visible(self, timeout=6):
        return self.is_visible(L.OTP_BY_PHONE, timeout)

    def read_otp(self):
        """Web demo hiện mã OTP ngay trong hộp thoại ('Mã OTP mô phỏng')."""
        return self.wait.until(lambda d: self.find(L.OTP_SHOWN).text.strip() or False)

    def enter_otp(self, code):
        self.enter_text(L.OTP_INPUT, code)
        self.click(L.OTP_CONFIRM)
        return self

    def register_ok(self, acct):
        self.fill_account(acct).submit()
        assert self.otp_modal_visible(15), "Không thấy hộp chọn kênh nhận OTP"
        self.choose_otp_channel()
        self.enter_otp(self.read_otp())
        self.wait_path("/login")
        return self

    def still_on_register(self):
        return self.path() == "/register"

    def error_shown(self):
        return self.has_any_text(config.REGISTER_ERROR_WORDS)
