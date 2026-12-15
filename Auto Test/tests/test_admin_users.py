from testdata import new_account
from pages.admin_pages import AdminUsersPage
from locators import AdminLocators as A


def test_USER_01_create_user(admin_driver):
    page = AdminUsersPage(admin_driver).load()
    acct = new_account("u")
    page.add_user(acct, "user")
    assert page.toast_has("tạo tài khoản mới thành công")
    page.search_user(acct.username)
    assert page.has_row(acct.username)


def test_USER_02_create_user_missing_fields(admin_driver):
    page = AdminUsersPage(admin_driver).load()
    page.open_add().submit_modal()                  # thiếu tên đăng nhập, mật khẩu (required)
    assert page.modal_visible(2)


def test_USER_03_edit_and_filter_by_role(admin_driver, staff_account):
    page = AdminUsersPage(admin_driver).load()
    acct = new_account("e")
    page.add_user(acct, "user")
    page.search_user(acct.username)
    assert page.has_row(acct.username)
    page.edit_email(acct.username, "da.sua." + acct.email)
    assert page.toast_has("cập nhật tài khoản thành công")
    page.search_user("")
    page.filter_role("staff")
    assert page.has_row(staff_account.username)
    assert page.rows() and all("staff" in t.lower() for t in page.row_texts())


def test_USER_04_lock_and_unlock(admin_driver, spare_customer):
    page = AdminUsersPage(admin_driver).load()
    page.search_user(spare_customer.username)
    assert page.has_row(spare_customer.username)
    assert not page.is_locked(spare_customer.username)
    page.toggle_lock(spare_customer.username)
    assert page.is_locked(spare_customer.username)
    page.toggle_lock(spare_customer.username)
    assert not page.is_locked(spare_customer.username)


def test_USER_05_cannot_lock_root_admin(admin_driver):
    page = AdminUsersPage(admin_driver).load()
    page.search_user("admin")
    assert page.has_row("admin")
    assert not page.lock_button_enabled("admin")     # nút khóa của Admin gốc bị vô hiệu
