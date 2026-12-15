import pytest

import config
from pages.home_page import HomePage


def test_SHOP_03_search_partial_keyword(driver):
    results = HomePage(driver).load().search("Đắc")
    assert results.url_has("Đắc")
    assert any("đắc" in t.lower() for t in results.wait_titles_contain("Đắc"))


@pytest.mark.parametrize("keyword", ["zzzkhongtontai123", "@#$%"])
def test_SHOP_05_search_no_result(driver, keyword):
    results = HomePage(driver).load().search(keyword)
    assert results.no_result_shown()
    assert results.titles() == []
