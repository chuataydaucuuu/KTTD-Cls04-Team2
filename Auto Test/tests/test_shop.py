import pytest

import config
from pages.login_page import LoginPage
from pages.admin_pages import AdminOrdersPage
from pages.home_page import HomePage
from pages.search_page import SearchPage


def test_SHOP_01_home_shows_products(driver):
    home = HomePage(driver).load()
    home.wait.until(lambda d: home.product_count() > 0)
    assert home.images_present()


@pytest.mark.parametrize("path", config.CATEGORY_URLS)
def test_SHOP_02_other_pages_load(driver, path):
    page = HomePage(driver).open(path)
    page.wait.until(lambda d: len(page.body_text()) > 50)
    assert page.path() == path
    assert "lỗi 404" not in page.body_text()


@pytest.mark.parametrize("keyword", ["Victor Hugo", "Paulo Coelho"])
def test_SHOP_04_search_by_author(driver, keyword):
    results = HomePage(driver).load().search(keyword)
    assert results.url_has(keyword)
    assert results.wait_has_results().titles()


def test_SHOP_06_filter_by_category(driver):
    results = HomePage(driver).load().apply_filters(category_index=1)
    assert "category=" in driver.current_url
    assert results.has_any_text(["bộ lọc đang áp dụng"], 6)
    assert results.titles() or results.no_result_shown()


def test_SHOP_07_filter_keyword_and_price(driver):
    results = HomePage(driver).load().apply_filters(min_price=0, max_price=150000, keyword="a")
    assert "maxprice=150000" in driver.current_url.lower()
    results.wait_has_results()
    prices = results.card_prices()
    assert prices and all(p <= 150000 for p in prices)


def test_SHOP_08_remove_filter_tag(driver):
    results = HomePage(driver).load().apply_filters(category_index=1)
    results.remove_category_tag()
    results.wait.until(lambda d: "category=" not in d.current_url)
    assert results.titles() or results.has_any_text(["hiển thị toàn bộ"], 6)


def test_SHOP_10_review_after_completed_order(driver, customer, new_order, as_admin):
    """Chỉ khách có đơn 'Đã hoàn thành' chứa sách này mới được đánh giá (dùng chung 1 trình duyệt)."""
    name = new_order()                                          # khách 'da' mua sách
    as_admin()
    orders = AdminOrdersPage(driver).load()
    assert orders.find_order(name)
    orders.set_status(name, "Đã hoàn thành")                    # admin hoàn thành đơn
    assert orders.wait.until(lambda d: "đã hoàn thành" in orders.status_of(name))
    home = LoginPage(driver).switch_user(customer) and HomePage(driver)
    results = home.search(config.BOOK_IN_STOCK)
    results.wait_titles_contain(config.BOOK_IN_STOCK)
    product = results.open_book(config.BOOK_IN_STOCK)
    comment = f"Sach rat hay {name}"
    product.submit_review(5, comment)
    assert product.has_any_text([comment], 8)
