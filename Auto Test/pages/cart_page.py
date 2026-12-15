import config
from locators import CartLocators as L
from pages.site_page import SitePage


class CartPage(SitePage):
    PATH = "/cart"

    def item_count(self):
        return self.count(L.REMOVE_BTNS)

    def wait_has_items(self):
        self.wait.until(lambda d: self.item_count() >= 1)
        return self

    def remove_first(self):
        before = self.item_count()
        self.click(L.REMOVE_BTNS)
        self.wait.until(lambda d: self.item_count() < before)
        return self

    def is_empty_shown(self):
        return self.has_any_text(config.EMPTY_CART_WORDS)

    def total(self):
        return self.money_after("tạm tính")

    def increase(self):
        old = self.total()
        self.click_present(L.PLUS)
        self.wait.until(lambda d: self.total() != old)
        return self

    def decrease(self):
        old = self.total()
        self.click_present(L.MINUS)
        self.wait.until(lambda d: self.total() != old)
        return self

    def plus_disabled(self):
        els = self.driver.find_elements(*L.PLUS)
        return bool(els) and not els[0].is_enabled()

    def increase_to_max(self, limit=300):
        """Bấm '+' tới khi nút bị vô hiệu (đã chạm tồn kho). Trả về True nếu chạm trần."""
        for _ in range(limit):
            if self.plus_disabled():
                return True
            self.driver.execute_script("arguments[0].click();", self.driver.find_elements(*L.PLUS)[0])
        return self.plus_disabled()

    def shipping_note_visible(self):
        return self.has_any_text(["miễn phí giao hàng", "miễn phí"], 3)

    def checkout(self):
        from pages.checkout_page import CheckoutPage
        self.click(L.CHECKOUT_BTN)
        self.wait_path("/checkout")
        return CheckoutPage(self.driver)
