"""Đọc số tiền người dùng nhập ở ô "Số tiền chuyển" trên ví MoMo."""

DIGITS = "0123456789"

def digits_value(digits):
    """Đổi chuỗi chữ số thành số nguyên; dữ liệu không hợp lệ trả về None."""
    if not isinstance(digits, str) or digits == "":
        return None
    def read_prefix(end):
        if end == 0:
            return 0
        last_digit = digits[end - 1]
        if last_digit not in DIGITS:
            return None
        prefix_value = read_prefix(end - 1)
        if prefix_value is None:
            return None
        return prefix_value * 10 + DIGITS.index(last_digit)
    return read_prefix(len(digits))


def parse_amount(text):
    """Đọc số tiền từ chuỗi; chuỗi không hợp lệ trả về None."""
    if not isinstance(text, str):
        return None
    cleaned = text.strip()
    if cleaned.endswith("đ"):
        cleaned = cleaned[:-1].strip()
    if cleaned == "":
        return None
    groups = cleaned.split(".")
    if len(groups) > 1 and not (1 <= len(groups[0]) <= 3):
        return None
    for group_index in range(len(groups)):
        group = groups[group_index]
        if group == "":
            return None
        if group_index > 0 and len(group) != 3:
            return None
        for character in group:
            if character not in DIGITS:
                return None
    return digits_value("".join(groups))


def total_amounts(texts):
    """Trả về (tổng tiền hợp lệ, số dòng không hợp lệ)."""
    def collect(index, total, invalid_count):
        if index == len(texts):
            return total, invalid_count
        amount = parse_amount(texts[index])
        if amount is None:
            return collect(index + 1, total, invalid_count + 1)
        return collect(index + 1, total + amount, invalid_count)
    return collect(0, 0, 0)

if __name__ == "__main__":
    for text in ("50000", "1.234.567đ", " 20.000 đ ", "0", "1.23.456", "12a", "", ".500", "1.000."):
        print(repr(text), "->", parse_amount(text))
    print("Tổng hóa đơn chia nhóm:", total_amounts(["120.000đ", "85.500", "abc", "1.000.000đ"]))
