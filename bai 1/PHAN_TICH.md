# Phân tích và thiết kế đơn thuốc An Khang

IT301 · Session 14 · Bài thực hành 03

## 1. Input / Output

Các giá trị nhập từ bàn phím đều là chuỗi. Hàm nghiệp vụ trả kết quả hoặc báo `ValueError`. Menu bắt lỗi, thêm tiền tố `Lỗi: ` và tiếp tục nhận lựa chọn.

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Trường hợp lỗi |
|---|---|---|---|
| 1. Tạo đơn | Số điện thoại và chuỗi thuốc, chẳng hạn `0987 654 321`, `AMOX x2` | Hàm trả `DT0004`. Menu in `Đã tạo đơn DT0004.` | Sai số điện thoại, dòng thuốc sai hoặc mã thuốc lặp. Sổ giữ nguyên. |
| 2 → 1. Xem đơn | Số điện thoại `0912345678` | Hàm trả `["DT0001", "DT0003"]`. Menu in `Các đơn: DT0001, DT0003` | Sai số điện thoại hoặc khách chưa có đơn. |
| 2 → 2. Xem thuốc mua nhiều nhất | Số điện thoại `0912345678` | Hàm trả `("VITC", 4)`. Menu in `Mua nhiều nhất: VITC (4)` | Sai số điện thoại hoặc khách chưa có đơn. |
| 3. Hủy đơn | Mã đơn, chẳng hạn ` dt0001 ` | Hàm trả `0912345678`. Menu in `Đã hủy đơn của khách 0912345678.` | Mã không tồn tại hoặc đã bị hủy. |
| 4. Thoát | Lựa chọn `4` | Khi còn 3 đơn, in `Đang lưu 3 đơn. Tạm biệt!` rồi kết thúc. | Không yêu cầu thêm dữ liệu. |

### Kiểm tra dữ liệu và năm bẫy của đề

| Tình huống | Đầu vào hoặc thao tác | Kết quả mong đợi |
|---|---|---|
| Số điện thoại sai | `12345` hoặc `1912345678` | `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0` |
| Bẫy 1. Trùng thuốc | `PARA x1, VITC x2, para x3` | `Lỗi: Thuốc lặp trong đơn: PARA` |
| Bẫy 2. Thiếu dấu x | `AMOX 2` | `Lỗi: Dòng thuốc sai dạng: AMOX 2` |
| Bẫy 2. Sai số lượng hoặc mã | `PARA x0`, `PARA x11`, `P x1`, `ABCDEFGHI x1` hoặc `PA-RA x1` | Từ chối từng trường hợp và giữ nguyên phần sai sau `Lỗi: Dòng thuốc sai dạng: `. |
| Bẫy 2. Dòng rỗng | `PARA x2,,VITC x1` | `Lỗi: Dòng thuốc sai dạng: ` với phần sai là chuỗi rỗng. |
| Bẫy 3. Đơn lỗi | Từ sổ mẫu, thử hai đơn lỗi rồi nhập `AMOX x2` cho `0987654321` | Hai lần lỗi đều giữ `next = 4`. Đơn hợp lệ có mã `DT0004`. |
| Bẫy 4. Hết đơn | Hủy `DT0001` và `DT0003` trong sổ mẫu rồi tra `0912345678` | Cả hai cách tra đều báo `Lỗi: Khách 0912345678 chưa có đơn`. |
| Bẫy 4. Hủy lại | Hủy `DT0003` lần thứ hai | `Lỗi: Không có đơn DT0003` |
| Bẫy 5. Dữ liệu lớn | Tạo 30.000 đơn chia đều cho 3.000 khách rồi tra mỗi khách một lần | Mỗi khách có 10 mã. Tổng độ dài các danh sách là 30.000, thời gian tối đa 3 giây. |
| Sai menu phụ | Chọn `3` khi tra cứu | `Lựa chọn không hợp lệ.` |
| Sai menu chính | Chọn `5` hoặc nhập chữ | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình

1. Gọi `make_book()` một lần để tạo sổ mẫu. Mỗi lượt in menu chính và đọc lựa chọn dưới dạng chuỗi.
2. Khi **tạo đơn**, bỏ khoảng trắng trong số điện thoại rồi kiểm tra đúng 10 chữ số, bắt đầu bằng 0. Tách thuốc theo dấu phẩy và giữ cả phần rỗng để phát hiện lỗi.
   - Mỗi phần phải có mã từ 2 đến 8 ký tự chữ cái Latin hoặc chữ số, một khoảng trắng trở lên, dấu `x` hoặc `X` và số lượng nguyên từ 1 đến 10.
   - Viết hoa mã trước khi kiểm tra trong tập `seen`. Nếu mã đã có thì báo lỗi ngay. Nếu hợp lệ, thêm mã vào tập và thêm cặp `(mã, số lượng)` vào danh sách thuốc theo thứ tự nhập.
   - Sau khi kiểm tra xong, tạo mã, ghi chi tiết vào `orders`, dùng `by_phone.setdefault(phone, []).append(order_id)` để nối mã vào danh sách của khách rồi tăng `next`.
3. Khi **tra cứu**, đọc số điện thoại và lựa chọn phụ. Với lựa chọn hợp lệ, chuẩn hóa số và lấy danh sách mã qua `by_phone.get(phone)`. Nếu không có đơn thì báo lỗi.
   - Chọn `1` để lấy bản sao danh sách mã và in theo thứ tự tạo.
   - Chọn `2` để duyệt các đơn của riêng khách đó, cộng số lượng theo từng mã thuốc vào dict `totals`, rồi chọn mã có tổng lớn nhất.
4. Khi **hủy đơn**, bỏ khoảng trắng hai đầu và viết hoa mã. Nếu mã có trong `orders`, lấy số điện thoại của đơn, xóa đơn và gỡ mã khỏi danh sách của khách. Xóa luôn khóa số điện thoại khi danh sách rỗng. Giữ nguyên `next`.
5. Khi **thoát**, đếm số đơn còn lại bằng `len(book["orders"])` và kết thúc vòng lặp. Dữ liệu nằm trong bộ nhớ suốt phiên chạy. Những lựa chọn khác quay về menu sau khi in kết quả hoặc thông báo lỗi.

### Khi hai thuốc có tổng bằng nhau

Giả sử đơn đầu có `AA x1, BB x4` và đơn sau có `AA x3`. Sau khi cộng hết, `totals` là `{"AA": 4, "BB": 4}`. Python giữ nguyên thứ tự thêm khóa khi cập nhật giá trị. Vì vậy `max(totals, key=totals.get)` chọn `AA`, thuốc xuất hiện trước, dù `BB` đạt tổng 4 sớm hơn.

## 3. Hai dict sau từng thao tác

`orders` lưu nội dung đơn theo mã. `by_phone` lưu danh sách mã theo số điện thoại. Mỗi đơn đang có trong sổ phải xuất hiện đúng một lần trong danh sách của khách tương ứng.

### Sổ mẫu

```python
orders = {
    "DT0001": {"phone": "0912345678", "items": [("PARA", 2), ("VITC", 1)]},
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
}
by_phone = {
    "0912345678": ["DT0001", "DT0003"],
    "0987654321": ["DT0002"],
}
```

Khách `0912345678` có hai đơn. Từ `DT0001` và `DT0003`, ta tính được `PARA = 2` và `VITC = 1 + 3 = 4`.

### Theo dõi toàn bộ kịch bản phím trong bộ kiểm tra

Để bảng gọn, **A** là `0912345678`, **B** là `0987654321`. Các số **1, 2, 3, 4** lần lượt là `DT0001`, `DT0002`, `DT0003`, `DT0004`. Cột `orders` chỉ ghi các khóa còn tồn tại vì nội dung từng đơn đã tạo không thay đổi. Đơn 4 của B chứa `[("AMOX", 2)]`.

| Lượt | Thao tác và kết quả | Khóa của `orders` | `by_phone` | `next` |
|---:|---|---|---|---:|
| 0 | Khởi tạo sổ mẫu | `{1, 2, 3}` | `{A: [1, 3], B: [2]}` | 4 |
| 1 | Tra đơn của A, nhận 1 và 3 | `{1, 2, 3}` | `{A: [1, 3], B: [2]}` | 4 |
| 2 | Tra thuốc của A, nhận `VITC (4)` | `{1, 2, 3}` | `{A: [1, 3], B: [2]}` | 4 |
| 3 | Tạo đơn cho B, lặp `PARA` | `{1, 2, 3}` | `{A: [1, 3], B: [2]}` | 4 |
| 4 | Tạo đơn cho B, sai dạng `AMOX 2` | `{1, 2, 3}` | `{A: [1, 3], B: [2]}` | 4 |
| 5 | B nhập `AMOX x2`, tạo đơn 4 | `{1, 2, 3, 4}` | `{A: [1, 3], B: [2, 4]}` | 5 |
| 6 | Tra `0900000000`, chưa có đơn | `{1, 2, 3, 4}` | `{A: [1, 3], B: [2, 4]}` | 5 |
| 7 | Chọn sai menu phụ của A | `{1, 2, 3, 4}` | `{A: [1, 3], B: [2, 4]}` | 5 |
| 8 | Hủy `dt0001` thành công | `{2, 3, 4}` | `{A: [3], B: [2, 4]}` | 5 |
| 9 | Hủy `DT0009`, mã không tồn tại | `{2, 3, 4}` | `{A: [3], B: [2, 4]}` | 5 |
| 10 | Tra đơn của A, chỉ còn 3 | `{2, 3, 4}` | `{A: [3], B: [2, 4]}` | 5 |
| 11 | Chọn sai menu chính | `{2, 3, 4}` | `{A: [3], B: [2, 4]}` | 5 |
| 12 | Thoát khi còn 3 đơn | `{2, 3, 4}` | `{A: [3], B: [2, 4]}` | 5 |

### Sổ ngay trước khi thoát

```python
orders = {
    "DT0002": {"phone": "0987654321", "items": [("AMOX", 1)]},
    "DT0003": {"phone": "0912345678", "items": [("VITC", 3)]},
    "DT0004": {"phone": "0987654321", "items": [("AMOX", 2)]},
}
by_phone = {
    "0912345678": ["DT0003"],
    "0987654321": ["DT0002", "DT0004"],
}
```

## 4. Thời điểm tạo mã đơn và độ phức tạp

### Vì sao chỉ cấp mã sau khi kiểm tra xong?

Nếu tăng bộ đếm trước khi kiểm tra, hai lượt nhập sai ở bước 3 và 4 sẽ lấy mất hai số 4 và 5. Đơn hợp lệ ở bước 5 khi đó sẽ nhảy tới `DT0006`. Kiểm tra toàn bộ dữ liệu trước khi ghi sổ giúp giữ nguyên cả hai dict và bộ đếm khi có lỗi.

Khi hủy đơn cũng không giảm bộ đếm. Ở cuối kịch bản, sổ còn 3 đơn nhưng `DT0004` vẫn tồn tại. Dùng số đơn hiện có cộng 1 sẽ tạo trùng mã. Dùng `next = 5` sẽ cấp đúng `DT0005`. Định dạng `:04d` thêm số 0 cho đủ ít nhất bốn chữ số và vẫn cho phép mã như `DT30000`.

### So sánh cách tra cứu

Gọi **n** là tổng số đơn trong sổ, **k** là số đơn của khách đang tra, **m** là tổng số dòng thuốc của khách và **s** là độ dài chuỗi thuốc của đơn mới. Bảng xét chi phí trung bình của dict và set, với số điện thoại đã chuẩn hóa có độ dài cố định.

| Thao tác | Thời gian | Giải thích |
|---|---|---|
| Lọc theo số điện thoại từ một list chung | O(n) | Phải kiểm tra từng đơn, kể cả đơn của khách khác. |
| Tìm danh sách qua `by_phone.get(phone)` | O(1) trung bình | Dùng số điện thoại làm khóa trực tiếp. |
| Trả danh sách từ `orders_of` | O(k) | Sao chép đúng k mã để bảo vệ dữ liệu trong sổ. In k mã cũng cần O(k). |
| Tìm thuốc mua nhiều nhất | O(k + m) | Duyệt k đơn, cộng m dòng thuốc rồi tìm tổng lớn nhất trong tối đa m mã thuốc. |
| Tạo đơn | O(s) | Đọc chuỗi một lượt theo từng phần và dùng set để phát hiện trùng. |
| Hủy đơn | O(k) | Tra mã trong dict trung bình O(1), sau đó tìm và xóa mã trong list của khách. |

Danh sách mã theo khách cần thêm O(n) bộ nhớ. Khi có 30.000 đơn chia đều cho 3.000 khách, cách lọc list phải xét **90.000.000** lượt đơn cho 3.000 lần tra. Với hai dict, chương trình thực hiện 3.000 lần tìm khóa và sao chép tổng cộng **30.000** mã.

### Kiểm chứng

Chạy `python kiem_tra.py` trong thư mục chứa bốn tệp. Bộ kiểm tra gốc đạt **5/5** mục trên Python 3.12.16. Đo riêng phần tạo 30.000 đơn và tra 3.000 khách bằng `time.perf_counter()` trên 5 sổ ban đầu rỗng cho thời gian trung vị **0,217 giây**. Thời gian thực tế phụ thuộc vào máy chạy.
