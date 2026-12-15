import pytest

import config
import flows
from flows import add_book_to_cart, fill_and_place
from pages.admin_pages import AdminOrdersPage
from testdata import ADMIN


def _to_checkout(home):
    return add_book_to_cart(home).go_to_cart().wait_has_items().checkout()


def test_PAY_01_shipping_fee_under_threshold(home):
    checkout = _to_checkout(home)
    subtotal = checkout.subtotal()
    assert subtotal is not None
    if subtotal >= config.FREE_SHIP_FROM:
        pytest.skip("Sách trong test có giá >= 300.000đ, đổi BOOK_IN_STOCK")
    assert checkout.text_has(config.SHIP_FEE_TEXT)


def test_PAY_02_free_shipping_from_threshold(home):
    cart = add_book_to_cart(home).go_to_cart().wait_has_items()
    while (cart.total() or 0) < config.FREE_SHIP_FROM and not cart.plus_disabled():
        cart.increase()
    if (cart.total() or 0) < config.FREE_SHIP_FROM:
        pytest.skip("Tồn kho không đủ để đạt 300.000đ")
    assert cart.checkout().text_has("miễn phí")


def test_PAY_03_order_cod(home):
    checkout = _to_checkout(home)
    fill_and_place(checkout, "Nguyen Van A", "cod")
    assert checkout.waiting_modal_shown()
    checkout.open("/profile?tab=orders")
    assert checkout.has_any_text(["nguyen van a", "chờ xử lý"], 10)


def test_PAY_04_order_bank_transfer(home):
    checkout = _to_checkout(home)
    fill_and_place(checkout, "Nguyen Van B", "bank")
    assert checkout.waiting_modal_shown()
    checkout.open("/profile?tab=orders")
    assert checkout.has_any_text(["chờ xác nhận thanh toán"], 10)


def test_PAY_05_missing_required_info(home):
    checkout = _to_checkout(home)
    checkout.place_order()                      # bỏ trống Họ tên, SĐT, Email, Địa chỉ (required)
    assert checkout.still_on_checkout()


def test_PAY_06_invalid_phone(home):
    checkout = _to_checkout(home)
    checkout.fill("Nguyen Van C", "123", "test@mail.com", "3 Pho Test").place_order()
    assert checkout.text_has("số điện thoại không hợp lệ")
    assert checkout.still_on_checkout()


def test_PAY_07_checkout_with_empty_cart(home):
    home.open("/checkout")
    home.wait_path("/cart")
    assert home.path() == "/cart"


def test_PAY_08_polling_modal_after_admin_confirm(home):
    driver = home.driver
    checkout = _to_checkout(home)
    name = "Poll Test"
    fill_and_place(checkout, name, "bank")
    assert checkout.waiting_modal_shown()
    customer_tab = driver.current_window_handle
    driver.switch_to.new_window("tab")                          # tab thứ 2 cùng trình duyệt = cùng dữ liệu
    flows.switch_to(driver, ADMIN)
    orders = AdminOrdersPage(driver).load()
    assert orders.find_order(name)
    orders.set_status(name, "Đã xác nhận")
    driver.close()
    driver.switch_to.window(customer_tab)
    assert checkout.confirmed_modal_shown(20)                   # modal tự cập nhật sau ≤3s (polling)
