from locators import AdminLocators as A
from pages.admin_pages import AdminOrdersPage
from pages.base_page import BasePage
from pages.login_page import LoginPage


def test_ORD_01_list_search_filter(driver, new_order, as_admin):
    name = new_order()
    as_admin()
    page = AdminOrdersPage(driver).load()
    assert 0 < len(page.rows()) <= 8                           # 8 đơn / trang
    assert name in page.wait.until(lambda d: page.row_texts() and page.row_texts()[0] or False)  # mới nhất lên đầu
    assert page.find_order(name)
    page.enter_text(A.O_SEARCH, "")
    page.select_text(A.O_STATUS_FILTER, "Chờ xử lý")
    assert page.rows() and set(page.all_statuses()) == {"chờ xử lý"}


def test_ORD_02_order_detail_modal(driver, new_order, as_admin):
    name = new_order()
    as_admin()
    page = AdminOrdersPage(driver).load()
    assert page.find_order(name)
    page.open_detail(name)
    assert page.modal_visible()
    assert page.has_any_text(["chi tiết đơn hàng #ord-"], 5)
    assert page.has_any_text([name.lower()], 3)


def test_ORD_03_admin_full_status_flow(driver, new_order, as_admin):
    name = new_order()
    as_admin()
    page = AdminOrdersPage(driver).load()
    assert page.find_order(name)
    for status in ("Đã xác nhận", "Đang giao", "Đã hoàn thành"):
        page.set_status(name, status)
        assert page.wait.until(lambda d: status.lower() in page.status_of(name))


def test_ORD_04_staff_valid_step(driver, new_order, as_staff):
    name = new_order()
    as_staff()
    page = AdminOrdersPage(driver).load()
    assert page.find_order(name)
    page.set_status(name, "Đã xác nhận")                       # bước kế tiếp hợp lệ
    assert page.wait.until(lambda d: "đã xác nhận" in page.status_of(name))


def test_ORD_05_staff_cannot_skip_status(driver, new_order, as_staff):
    name = new_order()
    as_staff()
    page = AdminOrdersPage(driver).load()
    assert page.find_order(name)
    assert not page.option_enabled(name, "Đã hoàn thành")      # nhảy cóc Chờ xử lý -> Hoàn thành bị vô hiệu
    assert page.option_enabled(name, "Đã xác nhận")            # bước kế tiếp thì được
    assert "chờ xử lý" in page.status_of(name)


def test_ORD_06_cancel_with_reason(driver, new_order, as_admin):
    name = new_order()
    as_admin()
    page = AdminOrdersPage(driver).load()
    assert page.find_order(name)
    page.cancel(name, reason="Khách đổi ý")
    assert page.wait.until(lambda d: "đã hủy" in page.status_of(name))


def test_ORD_07_cancel_without_reason(driver, new_order, as_admin):
    name = new_order()
    as_admin()
    page = AdminOrdersPage(driver).load()
    assert page.find_order(name)
    page.cancel(name, reason=None)                             # ô lý do 'required' -> bị chặn
    assert page.is_visible(A.O_CANCEL_REASON, 2)
    assert "đã hủy" not in page.status_of(name)


def test_ORD_08_profile_shows_only_own_orders(driver, customer, spare_customer, new_order):
    name = new_order()
    mine = LoginPage(driver).switch_user(customer) and BasePage(driver)
    mine.open("/profile?tab=orders")
    assert mine.has_any_text([name.lower()], 10)
    LoginPage(driver).switch_user(spare_customer)                # khách khác trong cùng trình duyệt
    theirs = BasePage(driver).open("/profile?tab=orders")
    assert not theirs.has_any_text([name.lower()], 3)
