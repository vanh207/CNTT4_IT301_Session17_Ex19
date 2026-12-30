"""Xếp vé theo lô trên máy bán vé ít bộ nhớ của FUTA: xếp từng lô rồi trộn các lô."""


def merge_by(left, right, key):
    """Có sẵn. Trộn hai list đã xếp theo key; bằng nhau thì left trước; trả list mới."""
    result, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if key(left[i]) <= key(right[j]):
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def split_batches(items, size):
    """Chia items thành các lô liên tiếp, mỗi lô tối đa size phần tử, mỗi lô đã xếp theo key giá (phần tử thứ hai)."""
    if isinstance(size, bool) or not isinstance(size, int) or size <= 0:
        return []
    return [sorted(items[i : i + size], key=lambda x: x[1]) for i in range(0, len(items), size)]


def merge_batches(batches):
    """Trộn các lô đã xếp theo vòng (cặp kề nhau); trả (list mới đã xếp, số lần trộn, số vòng trộn)."""
    if not batches:
        return [], 0, 0
    cur = [list(b) for b in batches]
    merges = rounds = 0  # đếm lần trộn và vòng trộn
    while len(cur) > 1:
        rounds += 1
        nxt = []
        for i in range(0, len(cur) - 1, 2):
            nxt.append(merge_by(cur[i], cur[i + 1], lambda x: x[1]))
            merges += 1
        if len(cur) % 2 == 1:
            nxt.append(cur[-1])
        cur = nxt
    return cur[0], merges, rounds


def sort_tickets(tickets, size):
    """Xếp vé (mã, giá) theo giá tăng, cùng giá giữ thứ tự vào; trả (list mới, dòng báo cáo) hoặc chuỗi lỗi."""
    if isinstance(size, bool) or not isinstance(size, int) or size <= 0:
        return "Kích thước lô phải là số nguyên dương"
    if not tickets:
        return [], "Số lô: 0 | Lần trộn: 0 | Vòng trộn: 0"
    batches = split_batches(tickets, size)
    merged, merges, rounds = merge_batches(batches)
    return merged, f"Số lô: {len(batches)} | Lần trộn: {merges} | Vòng trộn: {rounds}"


if __name__ == "__main__":
    tickets = [("V01", 290), ("V02", 250), ("V03", 310), ("V04", 250), ("V05", 275),
               ("V06", 330), ("V07", 265), ("V08", 250), ("V09", 290)]
    ranked, line = sort_tickets(tickets, 2)
    print(line)
    print(", ".join(code for code, price in ranked))
    print(sort_tickets(tickets, 100)[1], "|", sort_tickets(tickets, 1)[1])
    print(sort_tickets([], 4), "|", sort_tickets(tickets, 0))
