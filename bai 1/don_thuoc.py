"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""

import re


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def normalize_phone(phone_text):
    """Bỏ khoảng trắng và giữ nguyên số 0 đầu bằng cách dùng chuỗi."""
    phone = "".join(phone_text.split())
    if not re.fullmatch(r"0[0-9]{9}", phone):
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return phone


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    items = []
    seen = set()
    for part in text.split(","):
        line = part.strip()
        # Kiểm tra cả dòng để phát hiện dòng rỗng hoặc ký tự thừa.
        match = re.fullmatch(r"([A-Za-z0-9]{2,8})\s+[xX]([1-9]|10)", line)
        if not match:
            raise ValueError(f"Dòng thuốc sai dạng: {line}")

        code = match.group(1).upper()
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")
        seen.add(code)
        items.append((code, int(match.group(2))))
    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = normalize_phone(phone_text)
    items = parse_items(items_text)

    # Chỉ cấp mã và cập nhật sổ khi toàn bộ dữ liệu đã hợp lệ.
    order_id = f"DT{book['next']:04d}"
    book["orders"][order_id] = {"phone": phone, "items": items}
    book["by_phone"].setdefault(phone, []).append(order_id)
    book["next"] += 1
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = normalize_phone(phone_text)
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    # Trả bản sao để bên gọi không vô tình sửa danh sách trong sổ.
    return order_ids.copy()


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    totals = {}
    for order_id in orders_of(book, phone_text):
        for code, quantity in book["orders"][order_id]["items"]:
            totals[code] = totals.get(code, 0) + quantity

    # dict giữ thứ tự thêm khóa. Khi hòa, max chọn khóa đầu tiên.
    best_code = max(totals, key=totals.get)
    return best_code, totals[best_code]


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()
    if order_id not in book["orders"]:
        raise ValueError(f"Không có đơn {order_id}")

    order = book["orders"].pop(order_id)
    phone = order["phone"]
    order_ids = book["by_phone"][phone]
    order_ids.remove(order_id)
    if not order_ids:
        del book["by_phone"][phone]
    return phone
