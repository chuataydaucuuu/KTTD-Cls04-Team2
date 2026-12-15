import os

import pytest

import flows
from driver_factory import make_driver
from pages.login_page import LoginPage
from pages.register_page import RegisterPage
from testdata import ADMIN, CUSTOMER, SPARE, STAFF


def pytest_addoption(parser):
    parser.addoption("--headless", action="store_true", help="Chạy Chrome ẩn")


@pytest.fixture(scope="session")
def headless(request):
    return request.config.getoption("--headless")


@pytest.fixture
def driver(headless):
    """Mỗi test một trình duyệt mới = localStorage sạch = dữ liệu web trở về db.json -> test độc lập."""
    drv = make_driver(headless)
    yield drv
    drv.quit()


@pytest.fixture
def customer():
    return CUSTOMER


@pytest.fixture
def spare_customer():
    return SPARE


@pytest.fixture
def staff_account():
    return STAFF


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).load()


@pytest.fixture
def register_page(driver):
    return RegisterPage(driver).load()


@pytest.fixture
def home(login_page, customer):
    """Đã đăng nhập bằng khách hàng `da`, đang ở trang chủ."""
    return login_page.login_ok(customer)


@pytest.fixture
def admin_driver(driver):
    """Cùng trình duyệt, đã đăng nhập admin."""
    LoginPage(driver).load().login_as_admin()
    return driver


@pytest.fixture
def staff_driver(driver):
    LoginPage(driver).load().login_as(STAFF)
    return driver


@pytest.fixture
def as_admin(driver):
    """Đổi sang admin trong cùng trình duyệt: as_admin() / as_staff() / as_customer(acct)."""
    return lambda: flows.switch_to(driver, ADMIN)


@pytest.fixture
def as_staff(driver):
    return lambda: flows.switch_to(driver, STAFF)


@pytest.fixture
def new_order(driver, customer):
    """Khách `da` đặt 1 đơn trong CHÍNH trình duyệt này; trả về tên người nhận duy nhất của đơn."""
    return lambda payment="cod": flows.place_order(driver, customer, payment)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    drv = item.funcargs.get("driver")
    if rep.when == "call" and rep.failed and drv:
        try:  # chụp ảnh lỗi không được làm sập phiên pytest
            os.makedirs("reports", exist_ok=True)
            drv.save_screenshot(f"reports/{item.name}.png")
            from pytest_html import extras
            rep.extras = getattr(rep, "extras", [])
            rep.extras.append(extras.image(drv.get_screenshot_as_base64()))
        except Exception:
            pass
