"""Liệt kê các ô nhập / nút / link trên từng trang để chỉnh locators.py cho đúng.
Chạy:  py tools/dump_dom.py     ->  tạo file dump_dom.txt (gửi file này cho Claude nếu locator sai)"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait

import config

JS = """
return Array.from(document.querySelectorAll('input,textarea,select,button,a[href],form,h1,h2')).map(e => {
  const a = n => e.getAttribute(n) || '';
  return [e.tagName.toLowerCase(), 'id='+a('id'), 'name='+a('name'), 'type='+a('type'),
          'ph='+a('placeholder'), 'aria='+a('aria-label'), 'href='+a('href'),
          'class='+a('class').slice(0,60), 'text='+(e.innerText||'').trim().slice(0,40).replace(/\\n/g,' ')].join(' | ');
});"""


def dump(drv, name, out):
    out.write(f"\n===== {name}  ->  {drv.current_url}\n")
    for line in drv.execute_script(JS):
        out.write(line + "\n")


def main():
    drv = webdriver.Chrome()
    WebDriverWait(drv, 10)
    with open("dump_dom.txt", "w", encoding="utf-8") as out:
        def visit(path):
            drv.get(config.BASE_URL + path)
            drv.implicitly_wait(0)
            import time; time.sleep(2.5)
            dump(drv, path, out)
        for p in ["/", "/login", "/register", "/cart", "/checkout", "/search?q=conan", "/trang-khong-co",
                  "/book-hot", "/all-categories", "/blog", "/wishlist", "/profile"]:
            visit(p)
        links = drv.find_elements(By.CSS_SELECTOR, "a[href*='/product/']")
        drv.get(config.BASE_URL + "/")
        import time; time.sleep(2.5)
        href = next((e.get_attribute("href") for e in drv.find_elements(By.CSS_SELECTOR, "a[href*='/product/']")), None)
        if href:
            drv.get(href); time.sleep(2.5); dump(drv, "product detail", out)
        # hộp OTP của trang đăng ký
        from pages.register_page import RegisterPage
        from testdata import new_account
        try:
            RegisterPage(drv).load().fill_account(new_account()).submit()
            time.sleep(2); dump(drv, "register -> sau khi bấm Đăng ký (OTP)", out)
        except Exception as e:
            out.write(f"\n[register lỗi: {e}]\n")
        # phiên admin
        drv.get(config.BASE_URL + "/login"); time.sleep(2)
        drv.find_element(By.XPATH, "//input[@type='password']").send_keys(config.ADMIN_PASS)
        drv.find_element(By.XPATH, "//form[.//input[@type='password']]//input[not(@type='password')][1]").send_keys(config.ADMIN_USER)
        drv.find_element(By.XPATH, "//form[.//input[@type='password']]//button[1]").click()
        time.sleep(3)
        for p in ["/admin", "/admin/products", "/admin/categories", "/admin/orders", "/admin/users",
                  "/admin/interface", "/admin/settings"]:
            visit(p)
            try:  # mở modal "Thêm" để lấy cấu trúc form
                drv.find_element(By.XPATH, "//button[contains(.,'Thêm')]").click()
                time.sleep(1); dump(drv, p + " (modal Thêm)", out)
                drv.find_element(By.TAG_NAME, "body").send_keys(Keys.ESCAPE)
            except Exception:
                pass
    drv.quit()
    print("Xong -> dump_dom.txt")


if __name__ == "__main__":
    main()
