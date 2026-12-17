# PHÂN TÍCH BÀI 2: VehicleBoard

## 1. Vấn đề

Phương thức put cũ có ba lỗi:

- `pair = [code, status]` chỉ gán lại biến cục bộ, không thay đổi phần tử đang nằm trong bucket.
- Không dừng vòng lặp khi tìm thấy mã xe, nên chương trình vẫn thêm phần tử mới.
- Mỗi lần gọi put đều tăng _size, kể cả khi cập nhật xe đã tồn tại.

Ngoài ra, dữ liệu trong bucket phải là list `[code, status]` để có thể sửa trạng thái tại chỗ. Tuple không thể sửa phần tử.

## 2. Cách sửa

1. Tìm bucket bằng `_index(code)`.
2. Duyệt từng cặp trong bucket.
3. Nếu tìm thấy mã xe, gán `pair[1] = status` rồi `return`.
4. Nếu duyệt hết mà không thấy, thêm `[code, status]` và tăng `_size` đúng một lần.

## 3. Độ phức tạp

- put: trung bình O(1), trường hợp xấu nhất O(n) khi nhiều mã rơi vào cùng bucket.
- get: trung bình O(1), trường hợp xấu nhất O(n).
- count_status: O(n), với n là số xe khác nhau được lưu.
- size: O(1).

## 4. Điều cần kiểm tra

- Cập nhật một mã nhiều lần không làm tăng size.
- Hai mã cùng bucket vẫn được lưu thành hai cặp riêng.
- Cập nhật một xe không làm thay đổi trạng thái xe khác.
- count_status chỉ đếm trạng thái hiện tại, không đếm lịch sử cập nhật.
