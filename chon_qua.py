from functools import lru_cache
def choose_count_v1(n, k):
    """
    Giải pháp 1: Đệ quy theo công thức Pascal.
    T(n, k) = T(n-1, k-1) + T(n-1, k).

    Thời gian: O(2^n).
    Bộ nhớ phụ: O(n) do call stack.
    """
    if n < 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return choose_count_v1(n - 1, k - 1) + choose_count_v1(n - 1, k)


def choose_count_v2(n, k):
    """
    Giải pháp 2: Công thức nhân chia tổ hợp.
    Sử dụng tính đối xứng C(n,k) = C(n,n-k).

    Thời gian: O(min(k, n-k)).
    Bộ nhớ phụ: O(1).
    """
    if n < 0 or k < 0 or k > n:
        return 0
    if k == 0 or k == n:
        return 1
    k = min(k, n - k)
    result = 1
    for i in range(1, k + 1):
        result = result * (n - k + i) // i
    return result


@lru_cache(maxsize=None)
def prize_message(n, k):
    """Thông báo trên màn hình trò chơi, dùng giải pháp 2."""
    if n <= 0 or k <= 0:
        return "Dữ liệu trò chơi không hợp lệ."
    if k > n:
        return f"Không đủ ô: cần chọn {k} ô nhưng chỉ có {n} ô."
    result = choose_count_v2(n, k)
    return f"Có {result} cách chọn {k} ô trong {n} ô."

if __name__ == "__main__":
    print(prize_message(5, 2))
    print(prize_message(10, 10))
    print(prize_message(4, 6))
    print(prize_message(0, 1))
    print(prize_message(40, 20))
    print(prize_message(60, 30))