# Решения задач (05_sets) — см. TASKS.md


def only_in_first(a: set, b: set) -> set:
    return a - b


def all_unique(iterable) -> bool:
    seen = set()
    for x in iterable:
        if x in seen:
            return False
        seen.add(x)
    return True


def symmetric_diff(a: set, b: set) -> set:
    return a ^ b


def common_chars(words: list) -> set:
    non_empty = [w for w in words if w]
    if not non_empty:
        return set()
    result = set(non_empty[0])
    for w in non_empty[1:]:
        result &= set(w)
    return result


if __name__ == "__main__":
    assert only_in_first({1, 2, 3}, {2, 4}) == {1, 3}
    assert all_unique([1, 2, 3]) is True and all_unique([1, 1]) is False
    assert symmetric_diff({1, 2}, {2, 3}) == {1, 3}
    assert common_chars(["abc", "bcd"]) == {"b", "c"}
    print("05_sets: ок")
