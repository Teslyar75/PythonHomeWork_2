# Решения задач (06_dicts) — см. TASKS.md
# invert_dict: при дубликатах значений остаётся последний ключ


def invert_dict(d: dict) -> dict:
    out = {}
    for k, v in d.items():
        out[v] = k
    return out


def count_letters(text: str) -> dict:
    """Частоты всех символов кроме пробела."""
    d = {}
    for ch in text:
        if ch == " ":
            continue
        d[ch] = d.get(ch, 0) + 1
    return d


def merge_dicts(a: dict, b: dict) -> dict:
    return {**a, **b}


def group_by_length(words: list) -> dict:
    d = {}
    for w in words:
        n = len(w)
        d.setdefault(n, []).append(w)
    return d


if __name__ == "__main__":
    assert invert_dict({1: "a", 2: "b"}) == {"a": 1, "b": 2}
    assert count_letters("a a b") == {"a": 2, "b": 1}
    assert merge_dicts({"x": 1}, {"x": 2, "y": 3}) == {"x": 2, "y": 3}
    assert group_by_length(["a", "bb", "cc"]) == {1: ["a"], 2: ["bb", "cc"]}
    print("06_dicts: ок")
