import config
from pages.base_page import BasePage
from pages.home_page import HomePage


def test_SHOP_09_open_product_detail(driver):
    results = HomePage(driver).load().search(config.BOOK_IN_STOCK)
    results.wait_titles_contain(config.BOOK_IN_STOCK)
    product = results.open_book(config.BOOK_IN_STOCK)
    assert config.BOOK_IN_STOCK.lower() in product.title().lower()
    assert product.shows_price()
    assert product.add_button_visible()


def test_SHOP_11_not_found_page(driver):
    page = BasePage(driver).open("/trang-khong-co")
    assert page.has_any_text(["lỗi 404"], 8)
