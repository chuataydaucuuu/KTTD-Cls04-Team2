import pytest

from locators import AdminLocators as A
from pages.admin_pages import AdminSettingsPage, DashboardPage


def test_DASH_01_dashboard_stats_and_chart(admin_driver):
    page = DashboardPage(admin_driver).load()
    page.wait.until(lambda d: page.shows_stats())
    assert page.chart_visible()


@pytest.mark.parametrize("path,field,save,toast", [
    ("/admin/settings", A.S_SITE_NAME, A.S_SAVE, "đã lưu cài đặt hệ thống thành công"),
    ("/admin/interface", A.I_HEADLINE, A.I_SAVE, "đã lưu thay đổi giao diện thành công"),
], ids=["settings", "interface"])
def test_DASH_02_save_settings(admin_driver, path, field, save, toast):
    page = AdminSettingsPage(admin_driver).open(path)
    old = page.read(field)
    new = (old or "") + " Test"
    try:
        page.save(field, new, save)
        assert page.toast_has(toast)
        page.open(path)                                    # tải lại: dữ liệu đã lưu vào server
        assert page.read(field) == new
    finally:
        page.open(path)
        page.save(field, old or "", save)
