"""GUI_01..04: kiểm tra tự động phần đo được (layout không vỡ, ảnh tải, phần tử hiện) và
chụp ảnh vào reports/ để mắt người đánh giá màu Navy-Cam, font, độ đẹp."""
import os

import pytest

import config
from flows import add_book_to_cart
from locators import AdminLocators as A
from pages.admin_pages import AdminProductsPage
from pages.base_page import BasePage
from pages.home_page import HomePage


def shot(driver, name):
    os.makedirs("reports", exist_ok=True)
    driver.save_screenshot(f"reports/{name}.png")


@pytest.mark.parametrize("path", ["/login", "/register"])
def test_GUI_01_login_register_layout(driver, path):
    page = BasePage(driver).open(path)
    page.wait.until(lambda d: len(page.body_text()) > 20)
    ratio = driver.execute_script(
        "const f=document.querySelector('form'); return f ? f.getBoundingClientRect().width/window.innerWidth : 0;")
    assert 0 < ratio < 0.7                    # 2 cột: form chỉ chiếm một cột bên phải
    assert page.overflow_x() <= 1
    shot(driver, f"GUI_01{path.replace('/', '_')}")


@pytest.mark.parametrize("size", [(1440, 900), (375, 812)], ids=["desktop1440", "mobile375"])
def test_GUI_02_home_cards_and_responsive(driver, size):
    driver.set_window_size(*size)
    home = HomePage(driver).load()
    home.wait.until(lambda d: home.product_count() > 0)
    assert home.images_present()
    if not os.getenv("TAYF_OFFLINE"):                      # ảnh bìa tải từ internet
        home.wait.until(lambda d: home.images_loaded())
    assert home.overflow_x() <= 1
    assert "₫" in home.body_text()
    shot(driver, f"GUI_02_{size[0]}")


def test_GUI_02_out_of_stock_badge(driver):
    results = HomePage(driver).load().search(config.OUT_OF_STOCK_BOOK)
    results.wait_titles_contain(config.OUT_OF_STOCK_BOOK)
    assert results.out_of_stock_badge_visible()


def test_GUI_03_cart_summary_and_shipping_note(home):
    cart = add_book_to_cart(home).go_to_cart().wait_has_items()
    assert "₫" in cart.body_text()
    assert cart.has_any_text(["phí vận chuyển"], 3)
    assert cart.shipping_note_visible()
    shot(home.driver, "GUI_03_cart")


def test_GUI_04_admin_layout(admin_driver):
    page = AdminProductsPage(admin_driver).load()
    assert page.is_visible(A.SIDEBAR, 5)
    assert page.is_visible(A.TABLE, 5)
    page.open_add()
    assert page.modal_visible()
    shot(admin_driver, "GUI_04_admin_modal")


def test_GUI_04_staff_hides_admin_only_menu(staff_driver):
    page = BasePage(staff_driver)
    page.open("/admin")
    page.is_visible(A.SIDEBAR, 8)
    for href in ("/admin/users", "/admin/interface", "/admin/settings"):
        assert page.count(("css selector", f"a[href='{href}']")) == 0
