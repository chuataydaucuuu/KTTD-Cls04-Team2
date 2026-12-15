from locators import CheckoutLocators as L
from pages.site_page import SitePage


class CheckoutPage(SitePage):
    PATH = "/checkout"

    def fill(self, name="", phone="", email="", address=""):
        for loc, val in ((L.FULL_NAME, name), (L.PHONE, phone), (L.EMAIL, email), (L.ADDRESS, address)):
            if val:
                self.enter_text(loc, val)
        return self

    def choose_payment(self, method):
        self.click_present(L.PAY_COD if method == "cod" else L.PAY_BANK)
        return self

    def place_order(self):
        self.click(L.PLACE_ORDER)
        return self

    def still_on_checkout(self):
        return self.path() == "/checkout"

    def waiting_modal_shown(self):
        return self.has_any_text(["đang chờ cửa hàng xác nhận"], 15)

    def confirmed_modal_shown(self, timeout=20):
        return self.has_any_text(["đã xác nhận đơn hàng"], timeout)

    def subtotal(self):
        return self.money_after("tạm tính")

    def text_has(self, *words):
        return self.has_any_text(list(words), 4)
