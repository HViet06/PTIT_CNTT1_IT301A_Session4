## 1. Input / Output

- `digits_value(digits)`: Nhận chuỗi chữ số, trả về số nguyên. Trả về `None` nếu chuỗi rỗng hoặc chứa ký tự không hợp lệ.
- `parse_amount(text)`: Nhận chuỗi tiền, xử lý khoảng trắng, chữ `đ` và dấu chấm phân cách hàng nghìn. Trả về số nguyên hoặc `None` nếu dữ liệu sai.
- `total_amounts(texts)`: Nhận danh sách các khoản tiền, trả về tuple `(tổng tiền hợp lệ, số dòng không hợp lệ)`.

## 2. Ý tưởng thuật toán đệ quy

**Hàm `digits_value`:**

- Trường hợp cơ sở: Khi chuỗi không còn chữ số, trả về `0`.
- Phần đệ quy: Đọc tiền tố ngắn hơn rồi ghép chữ số cuối theo công thức:

  `giá trị = giá trị tiền tố * 10 + chữ số cuối`

- Mỗi lần gọi giảm độ dài phần cần xử lý đi 1, cho đến khi đạt trường hợp cơ sở.

**Hàm `total_amounts`:**

- Trường hợp cơ sở: Khi đã duyệt hết danh sách, trả về tổng tiền và số dòng lỗi.
- Phần đệ quy: Xử lý từng dòng, nếu hợp lệ thì cộng tiền, nếu không hợp lệ thì tăng bộ đếm lỗi.
- Mỗi lần gọi chuyển sang dòng tiếp theo.

## 3. Chạy tay digits_value("305")

Quá trình gọi đệ quy:

`read_prefix(3)` → `read_prefix(2)` → `read_prefix(1)` → `read_prefix(0)`

Khi quay lui:

- `read_prefix(0) = 0`
- `read_prefix(1) = 0 * 10 + 3 = 3`
- `read_prefix(2) = 3 * 10 + 0 = 30`
- `read_prefix(3) = 30 * 10 + 5 = 305`

Kết quả: `305`.

**Xử lý ký tự không hợp lệ:**

Với chuỗi `"30a5"`, khi gặp ký tự `a`, hàm trả về `None`. Giá trị `None` được truyền ngược lên các lời gọi trước đó. Các tầng đệ quy không tiếp tục phép tính, vì vậy toàn bộ chuỗi bị từ chối.

## 4. Quy trình xử lý parse_amount

1. Xóa khoảng trắng ở đầu và cuối chuỗi.
2. Loại bỏ chữ `đ` ở cuối nếu có, sau đó xóa khoảng trắng còn lại.
3. Kiểm tra cấu trúc các nhóm số:
   - Nhóm đầu có từ 1 đến 3 chữ số nếu có dấu chấm.
   - Các nhóm phía sau phải có đúng 3 chữ số.
   - Không cho phép nhóm rỗng hoặc ký tự ngoài `0-9`.
4. Nối các nhóm số và gọi `digits_value` để chuyển thành số nguyên.

Cần kiểm tra cấu trúc trước khi bỏ dấu chấm để tránh chấp nhận nhầm dữ liệu sai như `"1.23.456"`.

## 5. So sánh cách bỏ chữ số cuối và chữ số đầu

- **Bỏ chữ số cuối:** Dễ thực hiện vì chỉ cần đọc tiền tố ngắn hơn rồi nhân 10 và cộng chữ số cuối.
- **Bỏ chữ số đầu:** Phức tạp hơn vì phải xác định vị trí hàng của chữ số đầu. Ví dụ trong `"305"`, chữ số `3` có giá trị hàng trăm.

Vì vậy, bỏ chữ số cuối phù hợp hơn với bài toán này.

## 6. Độ phức tạp

Gọi `d` là số chữ số trong một khoản tiền và `n` là số dòng.

- `digits_value`: Thời gian `O(d)`, bộ nhớ ngăn xếp `O(d)`.
- `parse_amount`: Thời gian `O(d)` để chuẩn hóa, kiểm tra và chuyển đổi chuỗi.
- `total_amounts`: Thời gian `O(n × d)`, bộ nhớ ngăn xếp `O(n)`.

## 7. Kiểm thử

| STT | Đầu vào | Kết quả mong đợi | Kết quả thực tế |
|---|---|---|---|
| 1 | `digits_value("007")` | `7` | `7` |
| 2 | `parse_amount(" 20.000 đ ")` | `20000` | `20000` |
| 3 | `parse_amount("1.23.456")` | `None` | `None` |
| 4 | `parse_amount("12a")` | `None` | `None` |
| 5 | `parse_amount("")` | `None` | `None` |
| 6 | `parse_amount("0")` | `0` | `0` |
| 7 | `total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"])` | `(1205500, 1)` | `(1205500, 1)` |
| 8 | `total_amounts([])` | `(0, 0)` | `(0, 0)` |

Kết quả kiểm thử: **6/6 kiểm thử tự động đạt**.

Kết quả chạy chương trình chính:

```text
'50000' -> 50000
'1.234.567đ' -> 1234567
' 20.000 đ ' -> 20000
'0' -> 0
'1.23.456' -> None
'12a' -> None
'' -> None
'.500' -> None
'1.000.' -> None
Tổng hóa đơn chia nhóm: (1205500, 1)
```
