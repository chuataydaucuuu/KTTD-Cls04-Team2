# TayfBook – Page Object (Tuần 11) · đủ 72 test case

Web: https://web-pi-beige-94.vercel.app/ · Test design: TestDesign_TayfBook_Nhom3.xlsx
Locator viết theo SOURCE CODE thật của web (web_21.zip) và đã chạy thử trên bản build của web.

## Chạy (Windows)
    py -m pip install -r requirements.txt
    py -m pytest                  (xem Chrome chạy)      |   py -m pytest --headless
    run_3_times.bat               (chạy ổn định 3 lần liên tiếp, mỗi lần 1 báo cáo trong reports/)
Chạy Firefox/Edge: đặt TAYF_BROWSER=firefox hoặc edge.   Chạy web local: đặt TAYF_URL=http://...

## Điều quan trọng về dữ liệu
Bản Vercel KHÔNG có server: dữ liệu (user, đơn hàng, sách...) nằm trong localStorage của từng trình duyệt,
khởi tạo từ db.json. Vì vậy:
- Mỗi test mở 1 trình duyệt mới -> dữ liệu về lại db.json -> các test độc lập, chạy lại không bị lệch.
- Khách / admin / staff dùng CHUNG 1 trình duyệt trong một test (đăng xuất rồi đăng nhập đổi vai).
- Tài khoản dùng trong test (testdata.py): admin/123, staff/123456, khách da/123456 và abc/123456 (có sẵn trong db.json).
  Đăng ký và tạo người dùng dùng tài khoản mới sinh tự động.

## Cấu trúc
- locators.py         toàn bộ locator (chỉ sửa file này khi giao diện web đổi)
- pages/base_page.py  BasePage (WebDriverWait, click, nhập chữ, đọc URL/localStorage)
- pages/site_page.py  header: tìm kiếm, bộ lọc nâng cao, giỏ hàng, đăng xuất
- pages/login_page.py, register_page.py, home_page.py, search_page.py, product_page.py,
  cart_page.py, checkout_page.py, wishlist_page.py     các <Trang>Page phía khách
- pages/admin_page.py, admin_pages.py   Dashboard, Sản phẩm, Danh mục, Đơn hàng, Người dùng, Cài đặt
- conftest.py         fixture driver / home / admin_driver / staff_driver / new_order ...
- flows.py            luồng dùng lại (mua hàng, đổi vai) · tests/ · reports/ (--html)

## 72 test case -> test
AUTH_01-06, NF_02 test_login.py · AUTH_09-15 test_register.py · AUTH_07, 16 test_rbac.py · AUTH_08 test_logout.py
SHOP_03,05 test_search.py · SHOP_09,11 test_product_detail.py · SHOP_01,02,04,06,07,08,10 test_shop.py
CART_01-07 test_cart.py · PAY_01-08 test_checkout.py · PROD_01-05, CAT_01-03 test_admin_catalog.py
ORD_01-08 test_admin_orders.py · USER_01-05 test_admin_users.py · DASH_01-02 test_admin_dashboard.py
GUI_01-04 test_gui.py (đo tự động + ảnh trong reports/ để xem bằng mắt) · NF_01,03 test_nonfunction.py

## Ghi chú khác biệt giữa TC và web thực tế
- Ô 'required' (đăng nhập/đăng ký/thanh toán rỗng) bị TRÌNH DUYỆT chặn nên không có chữ báo lỗi: test kiểm tra
  vẫn ở lại trang và không gửi form.
- CART_04: web khóa nút '+' khi chạm tồn kho (không hiện thông báo lỗi). ORD_05, USER_05: web vô hiệu hóa
  lựa chọn / nút bấm thay vì báo lỗi.
- NF_01 (<2 giây) phụ thuộc mạng; NF_03 cần máy có Edge (không có thì tự bỏ qua).
