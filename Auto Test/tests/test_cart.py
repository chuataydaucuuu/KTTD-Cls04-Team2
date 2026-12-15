import config
from flows import add_book_to_cart
from pages.cart_page import CartPage
from pages.home_page import HomePage
from pages.wishlist_page import WishlistPage


def test_CART_01_add_to_cart(home):
    cart = add_book_to_cart(home).go_to_cart().wait_has_items()
    assert cart.item_count() == 1
    assert home.has_any_text([config.BOOK_IN_STOCK], 3)


def test_CART_02_add_without_login(driver):
    guest = HomePage(driver).load()
    product = add_book_to_cart(guest)               # chưa đăng nhập -> bị đưa tới /login
    product.wait_path("/login")
    assert product.path() == "/login"
    cart = CartPage(driver).open()
    assert cart.is_empty_shown()


def test_CART_03_out_of_stock_book(home):
    results = home.search(config.OUT_OF_STOCK_BOOK)
    results.wait_titles_contain(config.OUT_OF_STOCK_BOOK)
    assert results.out_of_stock_badge_visible()
    product = results.open_book(config.OUT_OF_STOCK_BOOK)
    assert product.is_out_of_stock()                # nút 'Đã hết hàng' bị vô hiệu
    assert product.go_to_cart().is_empty_shown()


def test_CART_04_cannot_exceed_stock(home):
    cart = add_book_to_cart(home).go_to_cart().wait_has_items()
    assert cart.increase_to_max()                   # nút '+' bị khóa khi chạm tồn kho


def test_CART_05_quantity_updates_total(home):
    cart = add_book_to_cart(home).go_to_cart().wait_has_items()
    t1 = cart.total()
    assert t1
    cart.increase()
    t2 = cart.total()
    assert t2 > t1
    cart.decrease()
    assert cart.total() == t1


def test_CART_06_remove_item(home):
    cart = add_book_to_cart(home).go_to_cart().wait_has_items()
    cart.remove_first()
    assert cart.item_count() == 0
    assert cart.is_empty_shown()


def test_CART_07_wishlist_toggle(home):
    results = home.search(config.BOOK_IN_STOCK)
    results.wait_titles_contain(config.BOOK_IN_STOCK)
    product = results.open_book(config.BOOK_IN_STOCK).set_favorite(False)   # đưa về trạng thái sạch
    product.set_favorite(True)
    wishlist = WishlistPage(home.driver).open()
    assert wishlist.has_book(config.BOOK_IN_STOCK)
    home.driver.back()
    product.set_favorite(False)
    assert not WishlistPage(home.driver).open().has_book(config.BOOK_IN_STOCK, 3)
