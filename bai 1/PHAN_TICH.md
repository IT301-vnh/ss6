# Phân tích lỗi: chèn điểm dừng vào lộ trình

## 1. Chạy tay chèn "Chợ Lớn" (mã hiện tại)

Sau khi thêm ba điểm bằng `append`, `_size = 3`, `_capacity = 4`, `moves = 0`. Vòng lặp cũ `range(index, self._size)` với `index = 1` chạy theo thứ tự `j = 1, 2`.

| Vòng (j) | Lệnh gán | _data sau vòng |
|---|---|---|
| Ban đầu | Chưa dịch | `["Đón khách", "Bến Thành", "Sân bay", None]` |
| 1 | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", None]` |
| 2 | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Bến Thành", "Bến Thành"]` |
| Kết thúc | `_data[1] = "Chợ Lớn"` | `["Đón khách", "Chợ Lớn", "Bến Thành", "Bến Thành"]` |

Vòng `j = 1` làm mất "Sân bay" do ghi đè ô 2 trước khi chuyển nó sang ô 3. Vòng `j = 2` tiếp tục sao chép giá trị "Bến Thành" vừa bị ghi đè. Dù `moves = 2`, kết quả sai thứ tự và mất dữ liệu.

## 2. Vòng dịch đúng chiều; chạy tay lại

Dịch từ cuối về đầu, bắt đầu tại ô `_size` và dừng sau khi đã dịch phần tử ở ô `index` sang ô `index + 1`. Trước đó cần mở rộng nếu mảng đầy.

```python
for j in range(self._size, index, -1):
    self._data[j] = self._data[j - 1]
    self.moves += 1
self._data[index] = value
self._size += 1
```

| Vòng (j) | Lệnh gán | _data sau vòng | moves |
|---|---|---|---:|
| Ban đầu | Chưa dịch | `["Đón khách", "Bến Thành", "Sân bay", None]` | 0 |
| 3 | `_data[3] = _data[2]` | `["Đón khách", "Bến Thành", "Sân bay", "Sân bay"]` | 1 |
| 2 | `_data[2] = _data[1]` | `["Đón khách", "Bến Thành", "Bến Thành", "Sân bay"]` | 2 |
| Kết thúc | `_data[1] = "Chợ Lớn"` | `["Đón khách", "Chợ Lớn", "Bến Thành", "Sân bay"]` | 2 |

Số lần dịch là `3 - 1 = 2`. Các điểm cũ được bảo toàn. Phép ghi điểm mới không tính vào `moves`.

## 3. Vì sao lần chèn thứ hai báo IndexError

Sau lần chèn đầu, `_capacity = 4`, `_size = 4`, vùng lưu trữ đã đầy. Mảng chỉ có các chỉ số 0, 1, 2, 3.

Trong mã cũ, `insert(-1, "Quận 3")` không chuẩn hóa chỉ số âm, nên vòng lặp chạy `j = -1, 0, 1, 2, 3`. Khi `j = 3`, lệnh `_data[4] = _data[3]` truy cập ô không tồn tại và gây `IndexError`. Các bước dịch trước đó cũng đã làm sai dữ liệu.

Cách sửa là kiểm tra trước khi dịch hoặc ghi giá trị: nếu `_size == _capacity` thì gọi `_resize(2 * self._capacity)`. Trong kịch bản này sức chứa tăng từ 4 lên 8, `_size` vẫn là 4 cho đến khi chèn xong. `copies` tăng 4 do sao chép bốn tham chiếu, còn `moves` chỉ đếm thao tác dịch khi chèn.

## 4. Chỉ số âm

Mã cũ chỉ giới hạn chỉ số dương vượt `_size`, nên `-1` giữ nguyên và Python hiểu các chỉ số âm theo độ dài vùng lưu trữ `_data`, không phải số điểm thực tế. Điều này làm vòng dịch sai vị trí; `-99` còn có thể gây `IndexError` ngay khi đọc ô không tồn tại.

Theo đặc tả, với `n = _size`, chuẩn hóa chỉ số như sau:

```python
if index < 0:
    index = max(0, self._size + index)
elif index > self._size:
    index = self._size
```

Với lộ trình có 4 điểm, `-1` thành `4 - 1 = 3`, tức chèn trước điểm cuối. `-99` thành `max(0, 4 - 99) = 0`, tức chèn đầu. Với `99`, chỉ số được giới hạn về `4`, tức chèn cuối. Quy tắc cũng đúng khi lộ trình rỗng.

## 5. Số tham chiếu phải dịch; Big-O

Với `n = 6` và chỉ số đã chuẩn hóa `i`, số tham chiếu phải dịch là `n - i`.

| Chèn vào | Số tham chiếu dịch |
|---|---:|
| 0 | 6 |
| 2 | 4 |
| len (6) | 0 |

- Tốt nhất: O(1), khi chèn cuối và còn chỗ trống.
- Xấu nhất: O(n), khi chèn đầu hoặc phải mở rộng mảng (kể cả chèn cuối khi đầy). Nếu vừa mở rộng vừa chèn đầu, có n lần chép và n lần dịch; tổng vẫn O(n).
- Nếu không mở rộng, bộ nhớ phụ O(1). Nếu mở rộng, vùng mới cần O(n) bộ nhớ bổ sung tại thời điểm sao chép.

## 6. Bộ dữ liệu thử

Mỗi dòng bắt đầu với một đối tượng `Route` mới, thêm các điểm ban đầu bằng `append`, sau đó gọi `insert(index, "X")`. Số lần chép trong bảng là phần tăng thêm của `copies` do lần chèn đó, không tính các lần mở rộng lúc tạo dữ liệu ban đầu.

| Dữ liệu | Kết quả mong đợi | Sau khi sửa (chạy thật) |
|---|---|---|
| Rỗng `[]`, index = 0 | `["X"]`, dịch 0 | `["X"]`, dịch 0, chép 0, capacity 1 |
| Đầy `["A", "B"]`, index = 0 | `["X", "A", "B"]`, dịch 2, chép 2, capacity 4 | `["X", "A", "B"]`, dịch 2, chép 2, capacity 4 |
| `["A", "B", "C"]`, index = -1 | `["A", "B", "X", "C"]`, dịch 1 | `["A", "B", "X", "C"]`, dịch 1, chép 0, capacity 4 |
| `["A", "B", "C"]`, index = -99 | `["X", "A", "B", "C"]`, dịch 3 | `["X", "A", "B", "C"]`, dịch 3, chép 0, capacity 4 |
| `["A", "B", "C"]`, index = 99 | `["A", "B", "C", "X"]`, dịch 0 | `["A", "B", "C", "X"]`, dịch 0, chép 0, capacity 4 |

Kết quả chạy `python lo_trinh.py`:

```text
Chèn Chợ Lớn vào chỉ số 1: ['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Sân bay'] | dịch: 2
Chèn Quận 3 trước điểm cuối: ['Đón khách', 'Chợ Lớn', 'Bến Thành', 'Quận 3', 'Sân bay']
Chèn Đổ xăng vào đầu: ['Đổ xăng', 'Đón khách', 'Chợ Lớn', 'Bến Thành', 'Quận 3', 'Sân bay']
Chèn cuối: ['Đổ xăng', 'Đón khách', 'Chợ Lớn', 'Bến Thành', 'Quận 3', 'Sân bay', 'Về nhà'] | số điểm: 7
```

Kết quả chạy `python -m pytest -q` với file test gốc:

```text
....                                                                     [100%]
4 passed in 0.04s
```
