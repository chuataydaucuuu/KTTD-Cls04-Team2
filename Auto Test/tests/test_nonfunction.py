import time

import pytest
from selenium.common.exceptions import WebDriverException

import config
from driver_factory import make_driver
from pages.home_page import HomePage
from pages.login_page import LoginPage


def test_NF_01_page_load_time(driver):
    t0 = time.perf_counter()
    home = HomePage(driver).load()
    home.wait.until(lambda d: home.product_count() > 0)
    home_time = time.perf_counter() - t0
    t0 = time.perf_counter()
    results = home.search(config.BOOK_IN_STOCK)
    results.wait_has_results()
    search_time = time.perf_counter() - t0
    print(f"Trang chủ: {home_time:.2f}s · Tìm kiếm: {search_time:.2f}s")
    assert home_time < config.LOAD_LIMIT_SECONDS
    assert search_time < config.LOAD_LIMIT_SECONDS


@pytest.mark.parametrize("browser", ["chrome", "edge"])
def test_NF_03_cross_browser_main_flow(headless, browser):
    try:
        drv = make_driver(headless, browser)
    except WebDriverException as e:
        pytest.skip(f"Không mở được {browser}: {str(e)[:80]}")
    try:
        home = HomePage(drv).load()
        home.wait.until(lambda d: home.product_count() > 0)
        results = home.search(config.BOOK_IN_STOCK)
        assert results.wait_titles_contain(config.BOOK_IN_STOCK)
        LoginPage(drv).load().login_as_admin()
    finally:
        drv.quit()
