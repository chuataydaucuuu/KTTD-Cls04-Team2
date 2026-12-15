"""Toàn bộ locator của TayfBook – viết theo source code thật của web (React + Tailwind).
Chỉ cần sửa file này khi giao diện web đổi."""
from selenium.webdriver.common.by import By

LOGIN_FORM = "//form[.//input[@type='password']]"
MODAL_X = "(//div[contains(@class,'z-[100]')])[last()]"          # component Modal.jsx
PLUS = "//button[.//*[contains(@class,'lucide-plus')]]"
MINUS = "//button[.//*[contains(@class,'lucide-minus')]]"


def by_label(text, scope=""):
    """Ô nhập đứng ngay sau <label> có chữ `text` (form admin không có name/id)."""
    return (By.XPATH, f"{scope}//label[contains(normalize-space(.),'{text}')]"
                      "/following::*[self::input or self::textarea or self::select][1]")


def row(text):
    return f"//tr[contains(.,'{text}')]"


def row_btn(text, title):
    return (By.XPATH, f"{row(text)}//button[@title='{title}']")


class HeaderLocators:
    SEARCH_INPUT = (By.CSS_SELECTOR, "input[placeholder^='Tìm tên sách']")
    FILTER_BTN = (By.CSS_SELECTOR, "button[title='Lọc nâng cao']")
    FILTER_CATEGORY = by_label("Danh mục sách")
    PRICE_MIN = (By.CSS_SELECTOR, "input[placeholder='Từ...']")
    PRICE_MAX = (By.CSS_SELECTOR, "input[placeholder='Đến...']")
    APPLY_FILTER = (By.XPATH, "//button[normalize-space(.)='Áp dụng lọc']")
    CART_LINK = (By.CSS_SELECTOR, "a[href='/cart']")
    LOGIN_ICON = (By.CSS_SELECTOR, "a[aria-label='Đăng nhập']")
    LOGOUT = (By.CSS_SELECTOR, "button[title='Đăng xuất']")


class LoginLocators:
    USERNAME = (By.XPATH, LOGIN_FORM + "//input[not(@type='password')][1]")
    PASSWORD = (By.XPATH, "//input[@type='password'][1]")
    SUBMIT = (By.XPATH, LOGIN_FORM + "//button[@type='submit']")


class RegisterLocators:
    USERNAME = (By.CSS_SELECTOR, "input[placeholder='nguyenvana']")
    EMAIL = (By.CSS_SELECTOR, "input[type='email']")
    PHONE = (By.CSS_SELECTOR, "input[type='tel']")
    PASSWORD = (By.XPATH, "(//input[@type='password'])[1]")
    CONFIRM = (By.XPATH, "(//input[@type='password'])[2]")
    SUBMIT = (By.XPATH, "//form//button[@type='submit']")
    OTP_BY_PHONE = (By.XPATH, "//button[contains(.,'Gửi OTP về Số điện thoại')]")
    OTP_SHOWN = (By.XPATH, "//span[contains(.,'Mã OTP mô phỏng')]/following-sibling::span")
    OTP_INPUT = (By.CSS_SELECTOR, "input[placeholder='Nhập 6 chữ số...']")
    OTP_CONFIRM = (By.XPATH, "//button[@type='submit' and contains(.,'Xác nhận')]")


class SearchLocators:
    PRODUCT_LINKS = (By.CSS_SELECTOR, "a[href*='/product/']")
    CARD_TITLES = (By.XPATH, "//a[contains(@href,'/product/')]/following-sibling::div//h3")
    CARDS = (By.XPATH, "//a[contains(@href,'/product/')]/parent::div")
    CARD_IMAGES = (By.XPATH, "//a[contains(@href,'/product/')]/following-sibling::div//img")
    TAG_CATEGORY_REMOVE = (By.XPATH, "//span[contains(.,'Danh mục:')]//a")
    OUT_OF_STOCK_BADGE = (By.XPATH, "//*[normalize-space(.)='Hết hàng']")


class ProductLocators:
    TITLE = (By.TAG_NAME, "h1")
    ADD_TO_CART = (By.XPATH, "//button[contains(.,'Thêm vào túi sách')]")
    SOLD_OUT_BTN = (By.XPATH, "//button[contains(.,'Đã hết hàng')]")
    WISH_BTN = (By.XPATH, "//button[@title='Thêm vào yêu thích' or @title='Xóa khỏi yêu thích']")
    REVIEW_TAB = (By.XPATH, "//button[starts-with(normalize-space(.),'Đánh giá')]")
    STARS = (By.XPATH, "//form//button[.//*[contains(@class,'lucide-star')]]")
    REVIEW_TEXT = (By.CSS_SELECTOR, "textarea[placeholder^='Chia sẻ trải nghiệm']")
    REVIEW_SUBMIT = (By.XPATH, "//button[contains(.,'Gửi đánh giá')]")


class CartLocators:
    REMOVE_BTNS = (By.XPATH, "//button[contains(.,'Gỡ bỏ')]")
    PLUS = (By.XPATH, PLUS)
    MINUS = (By.XPATH, MINUS)
    CHECKOUT_BTN = (By.CSS_SELECTOR, "a[href='/checkout']")


class CheckoutLocators:
    FULL_NAME = (By.CSS_SELECTOR, "input[name='customerName']")
    PHONE = (By.CSS_SELECTOR, "input[name='phone']")
    EMAIL = (By.CSS_SELECTOR, "input[name='email']")
    ADDRESS = (By.CSS_SELECTOR, "textarea[name='address']")
    PAY_COD = (By.CSS_SELECTOR, "input[name='payment'][value='cod']")
    PAY_BANK = (By.CSS_SELECTOR, "input[name='payment'][value='bank']")
    PLACE_ORDER = (By.XPATH, "//button[@type='submit' and contains(.,'Xác nhận đặt hàng')]")


class WishlistLocators:
    REMOVE_BTNS = (By.XPATH, "//button[normalize-space(.)='Xóa']")


class AdminLocators:
    MODAL = (By.XPATH, MODAL_X)
    MODAL_SUBMIT = (By.XPATH, MODAL_X + "//button[@type='submit']")
    CONFIRM_DELETE = (By.XPATH, "//button[normalize-space(.)='Đồng ý xóa']")
    ROWS = (By.XPATH, "//tbody/tr[td[not(@colspan)]]")
    TABLE = (By.TAG_NAME, "table")
    SIDEBAR_LINKS = (By.CSS_SELECTOR, "a[href^='/admin']")
    CHART_BARS = (By.XPATH, "//*[contains(@title,'₫')]")
    CHART_TITLE = (By.XPATH, "//h2[contains(.,'Biểu đồ doanh thu')]")
    SIDEBAR = (By.XPATH, "//aside | //nav[.//a[@href='/admin']]")

    # sản phẩm
    P_ADD = (By.XPATH, "//button[contains(.,'Thêm sản phẩm mới')]")
    P_SEARCH = (By.CSS_SELECTOR, "input[placeholder='Tìm theo tên sách, tác giả...']")
    P_CATEGORY_FILTER = (By.XPATH, "//select[.//option[contains(.,'Tất cả thể loại')]]")
    P_SORT = (By.XPATH, "//select[.//option[contains(.,'Giá: Thấp đến cao')]]")
    P_NAME, P_AUTHOR = by_label("Tên sách", MODAL_X), by_label("Tác giả", MODAL_X)
    P_PRICE, P_STOCK = by_label("Giá bán", MODAL_X), by_label("Số lượng kho", MODAL_X)
    P_CATEGORY_TICK = (By.XPATH, MODAL_X + "//label[.//input[@type='checkbox']][1]")
    NEXT_PAGE = (By.XPATH, "(//button[.//*[contains(@class,'lucide-chevron-right')]])[last()]")

    # danh mục
    C_ADD = (By.XPATH, "//button[contains(.,'Thêm danh mục mới')]")
    C_NAME = (By.CSS_SELECTOR, "input[placeholder='VD: Văn học cổ điển']")

    # người dùng
    U_ADD = (By.XPATH, "//button[contains(.,'Thêm người dùng mới')]")
    U_SEARCH = (By.CSS_SELECTOR, "input[placeholder^='Tìm kiếm theo tên đăng nhập']")
    U_ROLE_FILTER = (By.XPATH, "//select[.//option[contains(.,'Tất cả vai trò')]]")
    U_USERNAME, U_ROLE = by_label("Tên đăng nhập", MODAL_X), by_label("Vai trò", MODAL_X)
    U_EMAIL, U_PASSWORD = by_label("Email", MODAL_X), by_label("Mật khẩu", MODAL_X)

    # đơn hàng
    O_SEARCH = (By.CSS_SELECTOR, "input[placeholder^='Tìm theo mã đơn hàng']")
    O_STATUS_FILTER = (By.XPATH, "//select[.//option[contains(.,'Tất cả trạng thái')]]")
    O_CONFIRM_CHANGE = (By.XPATH, "//button[normalize-space(.)='Đồng ý cập nhật']")
    O_CANCEL_REASON = (By.CSS_SELECTOR, "textarea[placeholder^='Nhập chi tiết lý do hủy']")
    O_CANCEL_SUBMIT = (By.XPATH, "//button[contains(.,'Xác nhận hủy đơn')]")

    # cài đặt / giao diện
    S_SITE_NAME = by_label("Tên website")
    S_SAVE = (By.XPATH, "//button[@type='submit' and contains(.,'Lưu')]")
    I_SAVE = (By.XPATH, "//button[contains(.,'Lưu cấu hình')]")
    I_HEADLINE = (By.XPATH, "(//textarea)[1]")
