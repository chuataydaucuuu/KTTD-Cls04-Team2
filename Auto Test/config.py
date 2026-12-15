"""Cấu hình chung. Sửa trực tiếp ở đây hoặc đặt biến môi trường."""
import os

BASE_URL = os.getenv("TAYF_URL", "https://web-pi-beige-94.vercel.app")
TIMEOUT = int(os.getenv("TAYF_TIMEOUT", "20"))

# Tài khoản: xem testdata.py (admin/123 do nhóm cung cấp; khách, staff lấy từ db.json của web)
ADMIN_USER = "admin"
ADMIN_PASS = "123"

STORAGE_KEY_USER = "tayfbook_user"      # key localStorage (theo TC AUTH_08, NF_02)
BOOK_IN_STOCK = "Đắc Nhân Tâm"           # sách còn hàng dùng cho test giỏ hàng (đổi nếu hết hàng)

# Từ khoá thông báo trên web (đã đối chiếu với source code)
ERROR_WORDS = ["sai thông tin", "mật khẩu"]
LOCKED_WORDS = ["bị khóa"]
NOT_FOUND_WORDS = ["không tìm thấy kết quả"]
EMPTY_CART_WORDS = ["đang trống"]
REGISTER_ERROR_WORDS = ["không đúng định dạng", "phải gồm 10-11 số", "không khớp", "đã tồn tại", "đã được sử dụng", "đã được đăng ký"]
OTP_ERROR_WORDS = ["không chính xác", "hết hạn"]
OUT_OF_STOCK_BOOK = "Nhà Giả Kim"
CATEGORY_URLS = ["/book-hot", "/all-categories", "/blog", "/about"]
FREE_SHIP_FROM = 300000
SHIP_FEE_TEXT = "30.000"
LOAD_LIMIT_SECONDS = 2.0
