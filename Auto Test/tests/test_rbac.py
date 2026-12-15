import pytest

from pages.admin_pages import AdminUsersPage
from pages.login_page import LoginPage


def test_AUTH_07_locked_account(admin_driver, spare_customer):
    users = AdminUsersPage(admin_driver).load()
    users.search_user(spare_customer.username)
    assert users.has_row(spare_customer.username)
    users.toggle_lock(spare_customer.username)            # admin khóa tài khoản 'abc'
    page = LoginPage(admin_driver).reset_session()        # đăng xuất, thử đăng nhập bằng tài khoản bị khóa
    page.login(spare_customer.username, spare_customer.password)
    assert page.locked_shown()                            # 'Tài khoản ... đang bị khóa'
    assert page.still_on_login() and not page.is_logged_in()


@pytest.mark.parametrize("path", ["/admin/users", "/admin/interface", "/admin/settings"])
def test_AUTH_16_staff_blocked_from_admin_urls(staff_driver, path):
    page = LoginPage(staff_driver)
    page.open(path)
    page.wait.until(lambda d: page.path() == "/admin")           # bị đẩy về dashboard
    assert page.has_any_text(["không có quyền truy cập"], 6)
