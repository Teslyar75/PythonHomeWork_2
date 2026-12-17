# Решения задач (03_lists) — см. TASKS.md


def unique_preserve_order(items):
    seen = set()
    out = []
    for x in items:
        if x not in seen:
            seen.add(x)
            out.append(x)
    return out


def chunk(lst, size):
    if size <= 0:
        raise ValueError("size must be positive")
    return [lst[i : i + size] for i in range(0, len(lst), size)]


def running_sum(numbers):
    total = 0
    out = []
    for n in numbers:
        total += n
        out.append(total)
    return out


def merge_sorted(a, b):
    i, j = 0, 0
    res = []
    while i < len(a) and j < len(b):
        if a[i] <= b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1
    res.extend(a[i:])
    res.extend(b[j:])
    return res


if __name__ == "__main__":
    assert unique_preserve_order([1, 2, 1, 3, 2]) == [1, 2, 3]
    assert chunk([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    assert running_sum([1, 2, 3]) == [1, 3, 6]
    assert merge_sorted([1, 3], [2, 4]) == [1, 2, 3, 4]
    print("03_lists: ок")
