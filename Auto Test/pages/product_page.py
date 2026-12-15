from locators import ProductLocators as L
from pages.site_page import SitePage


class ProductPage(SitePage):
    def title(self):
        return self.find(L.TITLE).text.strip()

    def shows_price(self):
        return "₫" in self.body_text()

    def add_button_visible(self):
        return self.is_visible(L.ADD_TO_CART, 10)

    def is_out_of_stock(self):
        return self.is_visible(L.SOLD_OUT_BTN, 6) and not self.find(L.SOLD_OUT_BTN).is_enabled()

    def add_to_cart(self):
        self.click(L.ADD_TO_CART)
        return self

    # ----- yêu thích -----
    def is_favorite(self):
        return self.find(L.WISH_BTN).get_attribute("title") == "Xóa khỏi yêu thích"

    def set_favorite(self, wanted):
        if self.is_favorite() != wanted:
            self.click(L.WISH_BTN)
            self.wait.until(lambda d: self.is_favorite() == wanted)
        return self

    # ----- đánh giá (chỉ hiện sau khi khách có đơn 'Đã hoàn thành' chứa sách này) -----
    def review_form_visible(self):
        self.click(L.REVIEW_TAB)
        return self.is_visible(L.REVIEW_TEXT, 8)

    def submit_review(self, stars, comment):
        self.click(L.REVIEW_TAB)
        buttons = self.wait.until(lambda d: d.find_elements(*L.STARS))
        self.driver.execute_script("arguments[0].click();", buttons[stars - 1])
        self.enter_text(L.REVIEW_TEXT, comment)
        self.click(L.REVIEW_SUBMIT)
        return self
