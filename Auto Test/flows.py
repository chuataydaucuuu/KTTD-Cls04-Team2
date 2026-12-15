"""Luồng nghiệp vụ dùng lại. Mọi vai trò dùng CHUNG một trình duyệt vì dữ liệu web lưu trong localStorage."""
import random

import config
from pages.login_page import LoginPage
from testdata import ADMIN


def add_book_to_cart(home, book=None):
    """Từ trang bất kỳ (đã đăng nhập): tìm sách, mở chi tiết, thêm vào túi."""
    book = book or config.BOOK_IN_STOCK
    results = home.search(book)
    results.wait_titles_contain(book)
    return results.open_book(book).add_to_cart()


def fill_and_place(checkout, name, payment="cod", phone="0912345678"):
    checkout.fill(name, phone, "test@mail.com", "123 Duong Test, Ha Noi").choose_payment(payment).place_order()
    return checkout


def switch_to(driver, acct):
    return LoginPage(driver).switch_user(acct)


def place_order(driver, acct, payment="cod"):
    """Khách `acct` mua 1 cuốn và đặt hàng. Trả về Họ tên người nhận duy nhất để tìm đơn trong admin."""
    switch_to(driver, acct)
    from pages.home_page import HomePage
    checkout = add_book_to_cart(HomePage(driver)).go_to_cart().wait_has_items().checkout()
    name = f"Don{random.randint(10000, 99999)}"
    fill_and_place(checkout, name, payment)
    assert checkout.waiting_modal_shown(), "Không thấy hộp 'Đang chờ cửa hàng xác nhận' sau khi đặt hàng"
    return name
