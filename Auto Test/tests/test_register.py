from testdata import new_account


def test_AUTH_09_register_success(register_page):
    register_page.register_ok(new_account())
    assert register_page.path() == "/login"


def test_AUTH_10_register_empty(register_page):
    register_page.submit()                          # ô required -> trình duyệt chặn
    assert register_page.still_on_register()
    assert not register_page.otp_modal_visible(3)


def test_AUTH_11_invalid_phone(register_page):
    register_page.fill_account(new_account(), phone="123").submit()
    assert register_page.error_shown()
    assert not register_page.otp_modal_visible(3)


def test_AUTH_12_short_password(register_page):
    register_page.fill_account(new_account(), password="123", confirm="123").submit()
    assert register_page.still_on_register()        # minLength=6 -> trình duyệt chặn
    assert not register_page.otp_modal_visible(3)


def test_AUTH_13_confirm_mismatch(register_page):
    register_page.fill_account(new_account(), password="123456", confirm="654321").submit()
    assert register_page.error_shown()
    assert not register_page.otp_modal_visible(3)


def test_AUTH_14_duplicate_username(register_page):
    register_page.fill_account(new_account(), username="admin").submit()
    assert register_page.error_shown()               # 'Tên đăng nhập đã tồn tại'
    assert not register_page.otp_modal_visible(3)    # kiểm tra trùng TRƯỚC khi mở OTP


def test_AUTH_15_wrong_otp(register_page):
    register_page.fill_account(new_account()).submit()
    assert register_page.otp_modal_visible(15)
    register_page.choose_otp_channel()
    real = register_page.read_otp()
    register_page.enter_otp("000000" if real != "000000" else "111111")
    assert register_page.has_any_text(["không chính xác"], 6)
    assert register_page.still_on_register()
