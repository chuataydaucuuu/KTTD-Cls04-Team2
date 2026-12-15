import random

from locators import AdminLocators as A
from pages.admin_pages import AdminCategoriesPage, AdminProductsPage


def _name(prefix):
    return f"{prefix}{random.randint(10000, 99999)}"


# ----------------- Sản phẩm -----------------
def test_PROD_01_add_product(admin_driver):
    page = AdminProductsPage(admin_driver).load()
    name = _name("Sach")
    page.add_product(name, 99000, 10)
    assert page.toast_has("thêm sách mới thành công")
    page.search_name(name)
    assert page.has_row(name)


def test_PROD_02_add_product_without_category(admin_driver):
    page = AdminProductsPage(admin_driver).load()
    page.open_add().fill(name=_name("Loi"), price=50000).submit_modal()   # thiếu danh mục
    assert page.toast_has("chọn ít nhất 1 danh mục")
    assert page.modal_visible(2)


def test_PROD_03_edit_product(admin_driver):
    page = AdminProductsPage(admin_driver).load()
    name = _name("Sua")
    page.add_product(name, 50000, 5)
    page.search_name(name)
    assert page.has_row(name)
    new_name = name + "X"
    page.edit_product(name, name=new_name, price=77000, stock=9)
    assert page.toast_has("cập nhật sách thành công")
    page.search_name(new_name)
    assert page.has_row(new_name)
    assert "77.000" in page.row_text(new_name)


def test_PROD_04_delete_product(admin_driver):
    page = AdminProductsPage(admin_driver).load()
    name = _name("Xoa")
    page.add_product(name, 50000, 5)
    page.search_name(name)
    assert page.has_row(name)
    page.delete_product(name)
    assert page.toast_has("đã xóa sách")
    assert page.row_gone(name)


def test_PROD_05_search_filter_sort_paginate(admin_driver):
    page = AdminProductsPage(admin_driver).load()
    for i in range(3):                                          # 8 sách mẫu + 3 = 11 -> có trang 2
        page.add_product(_name("Pg"), 10000 * (i + 1), 5)
        assert page.toast_has("thêm sách mới thành công")
    assert len(page.rows()) == 10                               # 10 sản phẩm / trang
    first = page.row_texts()[0]
    page.next_page()
    page.wait.until(lambda d: page.row_texts() and page.row_texts()[0] != first)
    assert 0 < len(page.rows()) < 10
    page.go_page(1)
    page.sort_price_asc()
    page.wait.until(lambda d: page.prices_in_rows() == sorted(page.prices_in_rows()))
    page.sort_price_desc()
    page.wait.until(lambda d: page.prices_in_rows() == sorted(page.prices_in_rows(), reverse=True))
    page.filter_first_category()
    assert page.rows() or page.has_any_text(["không có cuốn sách nào phù hợp"], 3)
    page.select_index(A.P_CATEGORY_FILTER, 0)
    page.search_name("Pg")
    assert page.row_texts() and all("pg" in t.lower() for t in page.row_texts())


# ----------------- Danh mục -----------------
def test_CAT_01_add_category(admin_driver):
    page = AdminCategoriesPage(admin_driver).load()
    name = _name("DM")
    page.add_category(name)
    assert page.toast_has("thêm danh mục mới thành công")
    assert page.goto_row_page(name)


def test_CAT_02_add_category_empty(admin_driver):
    page = AdminCategoriesPage(admin_driver).load()
    before = len(page.rows())
    page.add_category("")                              # ô 'required' -> trình duyệt chặn
    assert page.modal_visible(2)
    assert len(page.rows()) == before


def test_CAT_03_rename_and_delete_category(admin_driver):
    page = AdminCategoriesPage(admin_driver).load()
    name = _name("DM")
    page.add_category(name)
    assert page.goto_row_page(name)
    new = name + "B"
    page.rename(name, new)
    assert page.toast_has("cập nhật danh mục thành công")
    assert page.goto_row_page(new)
    page.delete_category(new)
    assert page.toast_has("đã xóa danh mục")
