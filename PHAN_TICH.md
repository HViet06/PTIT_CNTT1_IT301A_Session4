## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `digits_value(digits)` | Chuỗi `str` gồm các chữ số từ `0` đến `9` | Số nguyên `int`; ví dụ `"2024"` → `2024`, `"007"` → `7`, `"0"` → `0` | `None` nếu chuỗi rỗng, chứa chữ cái, dấu âm, dấu chấm hoặc ký tự không phải chữ số; ví dụ `""`, `"12a3"`, `"-5"` |
| `parse_amount(text)` | Chuỗi `str` do người dùng nhập | Số nguyên `int`; chấp nhận dấu chấm phân nhóm hàng nghìn và chữ `đ` ở cuối | `None` nếu rỗng sau chuẩn hóa, chỉ có `"đ"`, có ký tự lạ, dấu phân nhóm sai hoặc nhóm chữ số sai |
| `total_amounts(texts)` | List `list[str]` chứa nhiều dòng tiền | Tuple `(tổng tiền hợp lệ, số dòng không hợp lệ)` | Dòng sai không làm dừng xử lý; dòng sai không được cộng và làm bộ đếm lỗi tăng 1. List rỗng trả về `(0, 0)` |

Ví dụ các bẫy của `parse_amount`:
- `" 20.000 đ "` → `20000`; khoảng trắng hai đầu và khoảng trắng trước `đ` được bỏ.
- `"đ"`, `""`, `"   "` → `None`.
- `"1.23.456"`, `"1234.567"`, `".500"`, `"1.000."`, `"1..000"` → `None`.
- `"12a"`, `"-5.000"`, `"5,000"` → `None`.
- `"0"` → `0`, là số tiền hợp lệ chứ không phải dữ liệu sai.

## 2. Ba câu hỏi kiểm tra

| Câu hỏi | `digits_value` | `total_amounts` |
|---|---|---|
| Cơ sở | Hàm ngoài trả `None` nếu chuỗi rỗng. Trong hàm phụ, khi `end == 0`, trả `0` vì tiền tố rỗng có giá trị 0. | Khi `index == len(texts)`, đã xử lý hết danh sách nên trả `(total, invalid_count)`. |
| Phần ghép | Lấy kết quả của tiền tố ngắn hơn, nhân 10 rồi cộng giá trị chữ số cuối: `prefix_value * 10 + DIGITS.index(last_digit)`. | Phân tích dòng hiện tại. Nếu hợp lệ thì cộng vào tổng; nếu sai thì tăng số dòng lỗi. Sau đó ghép với kết quả xử lý phần danh sách còn lại bằng lời gọi đệ quy tiếp theo. |
| Tiến về cơ sở | Mỗi lần gọi giảm `end` đi 1, tức là xét tiền tố ngắn hơn một chữ số. Cuối cùng `end` bằng 0. | Mỗi lần gọi tăng `index` đi 1, tức là chuyển sang dòng tiếp theo. Cuối cùng `index` bằng số dòng. |

## 3. Chạy tay `digits_value("305"); None được truyền lên thế nào

Các lời gọi đệ quy đi xuống:

| Lời gọi | Ký tự đang xét | Xử lý |
|---|---|---|
| `read_prefix(3)` | `"5"` | Gọi `read_prefix(2)` trước |
| `read_prefix(2)` | `"0"` | Gọi `read_prefix(1)` trước |
| `read_prefix(1)` | `"3"` | Gọi `read_prefix(0)` trước |
| `read_prefix(0)` | Tiền tố rỗng | Trường hợp cơ sở, trả về `0` |

Các giá trị khi quay lên:
- `read_prefix(1)`: `0 * 10 + 3 = 3`.
- `read_prefix(2)`: `3 * 10 + 0 = 30`.
- `read_prefix(3)`: `30 * 10 + 5 = 305`.

Kết quả cuối cùng là `305`.

**Khi gặp ký tự lạ:** giả sử đọc `"30a5"`. Tầng xử lý ký tự `"a"` phát hiện `"a" not in DIGITS` và trả về `None`. Tầng phía trên nhận `prefix_value is None` nên cũng trả về `None`, không thực hiện phép nhân cộng. Quy tắc này tiếp tục truyền lên các tầng còn lại, vì vậy toàn bộ chuỗi bị từ chối.

## 4. Các bước của `parse_amount`

Thứ tự xử lý:

1. **Bỏ khoảng trắng hai đầu** bằng `strip()`. Việc này giúp chấp nhận dữ liệu như `" 20.000 đ "`.
2. **Bỏ chữ `đ` ở cuối**, nếu có; sau đó tiếp tục `strip()` để bỏ khoảng trắng đứng trước chữ `đ`. Phải làm sau bước 1 để nhận diện đúng ký tự cuối chuỗi.
3. **Kiểm tra nhóm chữ số** bằng cách tách theo dấu chấm:
   - Nếu có dấu chấm: nhóm đầu có từ 1 đến 3 chữ số.
   - Nếu không có dấu chấm: chuỗi chữ số có thể có độ dài bất kỳ (ví dụ `"50000"`).
   - Mỗi nhóm phía sau dấu chấm phải có đúng 3 chữ số.
   - Không nhóm nào được rỗng.
   - Mọi ký tự trong nhóm phải thuộc `DIGITS`.
4. **Đọc chữ số:** nối các nhóm lại, bỏ dấu chấm, rồi gọi `digits_value()` để chuyển thành số nguyên.

Cần kiểm tra cấu trúc nhóm trước khi nối các nhóm. Nếu nối trước, các chuỗi sai như `"1.23.456"` có thể trở thành `"123456"` và bị đọc nhầm thành số hợp lệ.

## 5. Bỏ chữ số cuối và bỏ chữ số đầu

**Bỏ chữ số cuối:**
- Với `"305"`, trước tiên giải quyết `"30"`, rồi ghép chữ số cuối `5` theo công thức `giá trị tiền tố * 10 + 5`.
- Đây là cách phù hợp với đề bài vì chỉ cần kết quả của tiền tố ngắn hơn và chữ số cuối.

**Bỏ chữ số đầu:**
- Với `"305"`, có thể đọc chữ số đầu `3`, rồi ghép phần còn lại `"05"`.
- Muốn ghép đúng, cần biết chữ số đầu đang ở hàng nào (hàng trăm, hàng chục hay hàng đơn vị), hoặc phải biết độ dài phần còn lại để tính lũy thừa của 10.
- Nếu chỉ lấy giá trị chữ số đầu rồi cộng với kết quả phần còn lại thì sẽ sai, vì `3` trong `"305"` có giá trị hàng trăm chứ không phải giá trị 3.

## 6. Độ phức tạp

Gọi `d` là số chữ số và `n` là số dòng.

- `digits_value`: **O(d)** thời gian. Mỗi lời gọi xử lý một chữ số, giảm `end` đi 1 và không tạo chuỗi con. Độ sâu ngăn xếp đệ quy là **O(d)**.
- `parse_amount`: **O(d)** thời gian với dòng có tối đa `d` chữ số, vì việc tách nhóm, kiểm tra ký tự và đọc chữ số đều tuyến tính theo độ dài chuỗi.
- `total_amounts`: **O(n × d)** thời gian khi mỗi dòng có tối đa `d` chữ số, vì mỗi dòng được phân tích một lần và mỗi lần phân tích tốn tối đa O(d). Độ sâu đệ quy của hàm này là **O(n)**.

## 7. Bộ dữ liệu thử

Bảng dưới đây ghi kết quả dự kiến theo tính toán thủ công. Cột kết quả chạy thật được điền sau khi chạy `python doc_so_tien.py` và `python kiem_tra.py`.

| STT | Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---:|---|---:|---|
| 1 | `digits_value("007")` | `7` | `7` |
| 2 | `parse_amount(" 20.000 đ ")` | `20000` | `20000` |
| 3 | `parse_amount("đ")` | `None` | `None` |
| 4 | `parse_amount("1.23.456")` | `None` | `None` |
| 5 | `parse_amount("1234.567")` | `None` | `None` |
| 6 | `parse_amount(".500")` | `None` | `None` |
| 7 | `parse_amount("1.000.")` | `None` | `None` |
| 8 | `parse_amount("1..000")` | `None` | `None` |
| 9 | `parse_amount("12a")` | `None` | `None` |
| 10 | `parse_amount("-5.000")` | `None` | `None` |
| 11 | `parse_amount("5,000")` | `None` | `None` |
| 12 | `parse_amount("")` | `None` | `None` |
| 13 | `parse_amount("0")` | `0` | `0` |
| 14 | `total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"])` | `(1205500, 1)` | `(1205500, 1)` |
| 15 | `total_amounts([])` | `(0, 0)` | `(0, 0)` |

Kịch bản chạy chính của tệp phải in:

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