import json

import pytest

import config


def test_AUTH_01_login_success(login_page, customer):
    home = login_page.login_ok(customer)
    assert home.path() == "/"
    assert home.is_logged_in()


@pytest.mark.parametrize("field", ["email", "phone"])
def test_AUTH_02_login_by_email_or_phone(login_page, customer, field):
    ident = getattr(customer, field)
    if not ident:
        pytest.skip("Tài khoản có sẵn không có email/SĐT")
    home = login_page.login_ok(customer._replace(username=ident))
    assert home.is_logged_in()


def test_AUTH_03_login_admin(login_page):
    login_page.login_as_admin()
    assert login_page.path().startswith("/admin")
    assert login_page.is_logged_in()


def test_AUTH_04_login_empty(login_page):
    login_page.login("", "")                 # ô required -> trình duyệt chặn, không gửi form
    assert login_page.still_on_login()
    assert not login_page.is_logged_in()


def test_AUTH_05_wrong_password(login_page, customer):
    login_page.login(customer.username, customer.password + "_sai")
    assert login_page.error_shown()
    assert login_page.still_on_login()
    assert not login_page.is_logged_in()


def test_AUTH_06_unknown_account(login_page):
    login_page.login("khong_ton_tai_zzz", "matkhau123")
    assert login_page.error_shown()
    assert login_page.still_on_login()
    assert not login_page.is_logged_in()


def test_NF_02_password_not_stored(home):
    stored = json.loads(home.local_storage(config.STORAGE_KEY_USER))
    assert "password" not in stored
