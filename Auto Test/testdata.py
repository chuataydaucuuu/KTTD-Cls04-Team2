import random
import time
from collections import namedtuple

Account = namedtuple("Account", "username password fullname email phone")

# Tài khoản có sẵn trong db.json của web (bản Vercel lưu dữ liệu trong localStorage từng trình duyệt,
# được nạp từ db.json -> mỗi lần mở trình duyệt mới đều có đúng các tài khoản này)
ADMIN = Account("admin", "123", "", "", "")
STAFF = Account("staff", "123456", "", "staff@tayfbook.vn", "0901234567")
CUSTOMER = Account("da", "123456", "", "tr6996@gmail.com", "0987905777")
SPARE = Account("abc", "123456", "", "trinhduy6996@gmail.com", "0123456789")


def new_account(prefix="khach"):
    """Tài khoản mới (dùng cho test đăng ký / admin tạo người dùng)."""
    u = time.strftime("%m%d%H%M%S") + str(random.randint(10, 99))
    return Account(f"{prefix}{u}", "123456", "Khach Hang Test", f"{prefix}{u}@mail.com", "09" + u[-8:])
