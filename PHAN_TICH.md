# Phân tích và thiết kế: tra biển số ở cổng bãi xe

## 1. Input / Output

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| is_valid_plate | plate: str | True nếu 2 số + 1 chữ + 4 hoặc 5 số | Sai dạng, chứa chữ O, thiếu/thừa ký tự, rỗng: False |
| add | raw: str, vehicle: str | Đã ghi <biển> -> <xe>. (str) | Trùng: Biển số đã có...; sai dạng: Biển số không hợp lệ: <raw> |
| find | raw: str | Mã xe (str) hoặc None | Viết khác kiểu vẫn tìm được; không có trả None |
| find_similar | raw: str | List biển gần đúng theo LOOK_ALIKE | Nhầm 2 ký tự, cặp không thuộc LOOK_ALIKE: [] |
| gate_message | raw: str | Mở cổng: <biển> (<xe>) | Có gợi ý: Kiểm tra lại...; không có gợi ý: Không có xe: <biển> |

## 2. Chạy tay find_similar(30A-123.4S)

Chuẩn hóa thành 30A1234S (trên sổ có 30A12345, 51F88812, 30A12346, 29D55510):

| Vị trí | Ký tự | Ký tự thay | Biển sinh ra | Có trong sổ? |
|---|---|---|---|---|
| 0 | 3 | Không có | - | - |
| 1 | 0 | D | 3DA1234S | Không |
| 2 | A | Không có | - | - |
| 3 | 1 | I | 30AI234S | Không |
| 4 | 2 | Z | 30A1Z34S | Không |
| 5 | 3 | Không có | - | - |
| 6 | 4 | Không có | - | - |
| 7 | S | 5 | 30A12345 | Có |

Với 51F-BB8.12 (chuẩn hóa 51FBB812): thử đổi từng vị trí (ra 51F8B812, 51FB8812...) đều không có trong sổ vì biển đúng 51F88812 bị nhầm tới hai vị trí, nên trả về [].

## 3. Thiết kế find_similar, số biển sinh ra

Thay vì duyệt toàn bộ sổ xe, ở mỗi vị trí i của biển chuẩn hóa nếu ký tự nằm trong LOOK_ALIKE thì tạo biển mới bằng cách thay đúng ký tự đó rồi tra trong dict self.plates. Với biển 8 ký tự, sinh ra tối đa 8 biển (thực tế còn ít hơn vì chỉ đổi các ký tự có trong LOOK_ALIKE), mỗi lần tra dict mất O(1) nên tổng chi phí chỉ là O(L) với L <= 8 (tức O(1) theo số xe n).

## 4. So với cách duyệt mọi biển

- Duyệt mọi biển với 100.000 xe và 50.000 lần tra cần khoảng 100.000 * 50.000 = 5 tỉ phép so sánh biển.
- Cách sinh ứng viên và tra dict chỉ cần tối đa 8 * 50.000 = 400.000 lần tra O(1).

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| add(30a12345, XE1009) | Biển số đã có: 30A12345 (XE1001) | Biển số đã có: 30A12345 (XE1001) |
| add(3OA-111.11, XE1004) | Biển số không hợp lệ: 3OA-111.11 | Biển số không hợp lệ: 3OA-111.11 |
| gate_message(51F-BB8.12) | Không có xe: 51FBB812 | Không có xe: 51FBB812 |
| gate_message(290-555.10) | Kiểm tra lại: 29055510 có thể là 29D55510 (XE1005) | Kiểm tra lại: 29055510 có thể là 29D55510 (XE1005) |
| gate_message(30A-123.4S) | Kiểm tra lại: 30A1234S có thể là 30A12345 (XE1001) | Kiểm tra lại: 30A1234S có thể là 30A12345 (XE1001) |
| gate_message(30A-123.47) | Không có xe: 30A12347 | Không có xe: 30A12347 |

## 6. Độ phức tạp

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| is_valid_plate | O(1) (độ dài tối đa 8) | O(1) |
| add | O(1) trung bình (tra và ghi dict) | O(n) lưu n biển trong dict |
| find | O(1) trung bình | O(1) |
| find_similar | O(1) (tối đa 8 lần tra dict) | O(1) |
| gate_message | O(1) trung bình | O(1) |

## Nghiên cứu mở rộng

Nội dung tìm hiểu (bằng lời của bạn): Địa chỉ mở (open addressing) với dò tuyến tính lưu mọi khóa trực tiếp trong một mảng; khi ô băm đã đầy thì dò sang các ô kế tiếp (i + 1) % size cho tới khi gặp ô trống.

| Thử | Kết quả | Ghi chú |
|---|---|---|
| Hệ số tải 0,5 | Dò tuyến tính: 1.49, Chaining: 1.24 | Cả hai đều rất nhanh |
| Hệ số tải 0,75 | Dò tuyến tính: 2.37, Chaining: 1.37 | Dò tuyến tính bắt đầu tăng rõ hơn chaining |
| Hệ số tải 0,9 | Dò tuyến tính: 5.52, Chaining: 1.44 | Dò tuyến tính chậm đi rõ rệt do dồn cụm |
| Hệ số tải 0,99 | Dò tuyến tính: 32.86, Chaining: 1.49 | Dò tuyến tính rất tệ khi bảng gần đầy |

Phiên bản Python và máy đo: Python 3.15.2, MSI GF65

Kết luận gửi nhóm: Bảng địa chỉ mở phải giữ hệ số tải thấp (thường dưới 0,7–0,75) vì khi bảng gần đầy các khóa bị dồn thành từng cụm dài làm số bước dò tăng vọt; từ hệ số tải 0,9 trở lên dò tuyến tính bắt đầu tệ rõ rệt (từ 5.52 lên 32.86 lần dò ở 0,99) trong khi chaining vẫn giữ quanh 1.5 lần.

Nguồn đã đọc:

1. Google AI
