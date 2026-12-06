# Phân tích và thiết kế: hàng chờ đơn ở bếp trung tâm

## 1. Input / Output

| Thao tác | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `KitchenQueue(capacity)` | `capacity`: int dương | Đối tượng hàng đợi mới, chứa đúng capacity ô None; `__init__` trả None | 0, số âm, float, chuỗi, bool: ValueError("Sức chứa phải là số nguyên dương"); capacity = 1 hợp lệ |
| `enqueue(code)` | Mã đơn, thường là str; có thể là int như test gốc | True, thêm vào cuối hàng | Đầy: False, không đổi trạng thái; khi có ô trống ở đầu mảng thì dùng lại ô đó |
| `dequeue()` | Không có tham số ngoài self | Mã đơn đầu hàng (cùng kiểu với code), đồng thời xóa đơn | Rỗng: None; ô vừa lấy được gán None; không dịch phần tử |
| `peek()` | Không có tham số ngoài self | Mã đơn đầu hàng, không xóa | Rỗng: None; vẫn đọc đúng khi hàng quay vòng |
| `size()` | Không có tham số ngoài self | int: số đơn hiện có | Rỗng: 0; đầy: capacity; hàng 1 chỗ: 0 hoặc 1 |
| `is_full()` | Không có tham số ngoài self | bool: True nếu số đơn bằng capacity, ngược lại False | Hàng đầy trả True; hàng rỗng hoặc chưa đầy trả False |
| `to_list()` | Không có tham số ngoài self | list mới chứa các đơn theo FIFO | Rỗng: []; khi quay vòng vẫn trả đúng thứ tự logic thay vì thứ tự vật lý |

Mã đơn trong nghiệp vụ không phải None (None là giá trị báo hàng rỗng). Không thêm kiểm tra kiểu mã đơn ngoài yêu cầu đề bài; test gốc sử dụng cả số nguyên.

## 2. Thông tin cần lưu thêm; vùng lưu trữ qua từng bước của bẫy 2

Sử dụng hàng đợi vòng (circular queue), đảm bảo FIFO: First In, First Out.

- `_data`: list có đúng capacity ô, cấp phát một lần khi khởi tạo.
- `_capacity`: sức chứa cố định.
- `_head`: chỉ số vật lý của đầu hàng; khi rỗng đây là vị trí ghi kế tiếp.
- `_size`: số đơn đang chờ, giúp phân biệt trạng thái đầy và rỗng.
- Không cần lưu thêm tail vì có thể tính trực tiếp từ head và size.

Ví dụ capacity = 3. Mỗi cột trong vùng lưu trữ tương ứng một ô vật lý (chỉ số 0, 1, 2); `—` là None.

| Bước | Ô 0 | Ô 1 | Ô 2 | `_head` | `_size` | Hàng logic FIFO |
|---|---|---|---|---:|---:|---|
| Khởi tạo | — | — | — | 0 | 0 | [] |
| Thêm A | A | — | — | 0 | 1 | [A] |
| Thêm B | A | B | — | 0 | 2 | [A, B] |
| Thêm C | A | B | C | 0 | 3 | [A, B, C] |
| Lấy A | — | B | C | 1 | 2 | [B, C] |
| Lấy B | — | — | C | 2 | 1 | [C] |
| Thêm D | D | — | C | 2 | 2 | [C, D] |
| Thêm E | D | E | C | 2 | 3 | [C, D, E] |
| Lấy C | D | E | — | 0 | 2 | [D, E] |
| Lấy D | — | E | — | 1 | 1 | [E] |
| Lấy E | — | — | — | 2 | 0 | [] |

Khi thêm D và E, vùng nhớ dùng lại hai ô 0 và 1; C vẫn đứng đầu hàng dù ở ô 2.

## 3. Công thức ô ghi và ô đầu hàng

Gọi C là capacity, h là head và n là size. Luôn có `0 <= h < C` và `0 <= n <= C`.

- Khi thêm và n < C: `tail = (h + n) % C`, gán `_data[tail] = code`, tăng size lên 1. Khi n = C thì trả False ngay.
- Khi lấy và n > 0: đọc `_data[h]`, gán ô đó thành None, tính `head = (h + 1) % C`, giảm size đi 1. Khi n = 0 thì trả None ngay.
- Đơn thứ i theo thứ tự FIFO nằm tại `(h + i) % C`, với i chạy từ 0 đến n - 1.

Phép chia lấy dư `% C` đưa chỉ số về khoảng 0 đến C - 1. Ví dụ C = 3, head = 2 và size = 1 thì vị trí ghi D là `(2 + 1) % 3 = 0`. Sau khi lấy C ở ô 2, đầu hàng trở về `(2 + 1) % 3 = 0`.

Không cần dịch các phần tử. Khi lấy đơn, gán None giúp vùng lưu trữ không còn giữ tham chiếu đến đối tượng vừa lấy.

## 4. So với list và pop(0)

Với list có m đơn, `pop(0)` phải dịch m - 1 tham chiếu về trước một ô. Chi phí thời gian là O(m), tối đa O(capacity).

Giả sử hàng luôn được bổ sung để có đủ 50 đơn ngay trước mỗi lần lấy (trường hợp xấu nhất):

- Một lần lấy: 50 - 1 = 49 tham chiếu phải dịch.
- 200.000 lần lấy: 200.000 × 49 = **9.800.000 lượt dịch tham chiếu**.
- Hàng đợi vòng: **0 lượt dịch tham chiếu của các đơn còn lại**, chỉ cập nhật ô vừa lấy và chỉ số head.

Nếu số đơn chờ thay đổi thì tổng số lần dịch thực tế bằng tổng (m - 1) của các lần lấy thành công, không nhất thiết đạt 9.800.000. Trong kịch bản mẫu, trước mỗi lần lấy có 41 đơn, nên bản list sẽ dịch 199.960 × 40 = 7.998.400 tham chiếu.

### 4.1. Nếu được phép tự mở rộng như mảng động

Khi đầy, có thể cấp mảng mới gấp đôi capacity. Không chép theo chỉ số vật lý từ 0 đến capacity - 1 vì thứ tự FIFO có thể bị đảo. Phải chép từ head theo thứ tự logic:

```python
new_capacity = 2 * self._capacity
new_data = [None] * new_capacity
for i in range(self._size):
    new_data[i] = self._data[(self._head + i) % self._capacity]
self._data = new_data
self._capacity = new_capacity
self._head = 0
# _size giữ nguyên
```

Ví dụ vùng cũ `[D, E, C]`, head = 2, size = 3. Vùng mới là `[C, D, E, None, None, None]`, head = 0; đơn tiếp theo ghi vào ô 3.

Lần mở rộng tốn O(capacity) thời gian và O(capacity) bộ nhớ bổ sung; nếu tăng gấp đôi, enqueue có chi phí O(1) trung bình phân bổ (amortized). Đây chỉ là phương án mở rộng trong tương lai, không triển khai vào bài hiện tại vì đề yêu cầu bộ nhớ cố định.

## 5. Bộ dữ liệu thử

Kết quả mong đợi được xác định theo FIFO và các công thức trước khi đối chiếu với chương trình. Mỗi trường hợp dùng hàng mới, riêng trường hợp 3 tiếp tục trường hợp 2.

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| 1. capacity=5; thêm A, B, C; lấy 2 đơn | Thêm [True, True, True]; lấy A, B; peek C; size 1; list ['C'] | Thêm [True, True, True]; lấy A, B; peek C; size 1; list ['C'] — Đạt |
| 2. capacity=2; thêm A, B, C (bẫy 1) | [True, True, False]; đầy True; list ['A', 'B'] | [True, True, False]; đầy True; list ['A', 'B'] — Đạt |
| 3. Lấy 3 lần từ hàng ở trường hợp 2 (bẫy 1) | ['A', 'B', None]; peek None; size 0; đầy False; list [] | ['A', 'B', None]; peek None; size 0; đầy False; list [] — Đạt |
| 4. capacity=3; thêm A, B, C; lấy A, B; thêm D, E; lấy hết (bẫy 2) | Vùng [D, E, C]; list ['C', 'D', 'E']; đầy True; lấy C, D, E; vùng cuối toàn None | Vùng ['D', 'E', 'C']; list ['C', 'D', 'E']; đầy True; lấy C, D, E; vùng cuối [None, None, None] — Đạt |
| 5. capacity=1; với k=0..4, thêm k, thêm 99, lấy (bẫy 3) | Mỗi lượt (True, False, k); cuối [None] | [(True, False, 0), (True, False, 1), (True, False, 2), (True, False, 3), (True, False, 4)]; cuối [None] — Đạt |
| 6. capacity=3; thêm A, B, C rồi lấy hết (bẫy 4) | `_data` = [None, None, None] | [None, None, None] — Đạt |
| 7. capacity lần lượt 0, -3, 2.5, '3', True | Mỗi đầu vào phát sinh ValueError đúng thông báo | Cả 5 đầu vào báo ValueError: Sức chứa phải là số nguyên dương — Đạt |
| 8. capacity=50; thêm 200.000 số từ 0; lấy 1 khi size > 40 (bẫy 5) | size 40; peek 199960; list 199960..199999; vùng 50 ô, cùng đối tượng; dưới 1 giây | size 40; peek 199960; list đúng; 50 ô, cùng đối tượng; 0,0719 giây — Đạt |

### Kết quả pytest (giữ nguyên 8 test gốc)

```text
........                                                                 [100%]
8 passed in 0.14s
```

### Kết quả chạy python hang_cho_vong.py

```text
Thêm 4 đơn: [True, True, True, False]
Nấu: GF1 | đầu hàng: GF2 | hàng: ['GF2', 'GF3']
Thêm GF5: True | hàng: ['GF2', 'GF3', 'GF5'] | đầy: True
Nấu hết: ['GF2', 'GF3', 'GF5', None] | còn: 0
200.000 đơn, đã nấu: 199960 | đang chờ: 40 | đầu hàng: GF199960
```

Thời gian đo trên môi trường chạy thử hiện tại; có thể khác trên máy khác. Test gốc kiểm tra cả các thao tác cấm trên `_data` và giới hạn 1 giây.

## 6. Độ phức tạp

Gọi C = capacity và n = số đơn hiện có, 0 <= n <= C.

| Thao tác | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Khởi tạo | O(C) | O(C) cho vùng lưu trữ; O(1) cho metadata |
| enqueue | O(1) | O(1) |
| dequeue | O(1) | O(1) |
| peek | O(1) | O(1) |
| size | O(1) | O(1) |
| is_full | O(1) | O(1) |
| to_list | O(n), xấu nhất O(C) | O(n) cho list kết quả; O(1) ngoài kết quả |

Tổng bộ nhớ thường trực của hàng đợi là O(C), không tăng theo tổng số đơn đã xử lý. Vùng `_data` được cấp đúng C ô và giữ nguyên kích thước. `to_list` được phép tạo list kết quả riêng theo hợp đồng của đề, không làm thay đổi vùng lưu trữ.
