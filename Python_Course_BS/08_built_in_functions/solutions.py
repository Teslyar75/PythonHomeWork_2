# Решения задач (08_built_in_functions) — см. TASKS.md


def safe_int_list(strings: list) -> list:
    out = []
    for s in strings:
        try:
            out.append(int(s))
        except (ValueError, TypeError):
            out.append(None)
    return out


def truthy_values(items: list) -> list:
    return [x for x in items if bool(x)]


def indexed_upper(words: list) -> list:
    return [(i, w.upper()) for i, w in enumerate(words)]


def product_if_all_numbers(*args):
    if not args:
        return None
    if not all(isinstance(x, (int, float)) for x in args):
        return None
    p = 1.0
    for x in args:
        p *= float(x)
    return p


if __name__ == "__main__":
    assert safe_int_list(["1", "x", "3"]) == [1, None, 3]
    assert truthy_values([0, 1, "", "a"]) == [1, "a"]
    assert indexed_upper(["a", "b"]) == [(0, "A"), (1, "B")]
    assert product_if_all_numbers(2, 3, 0.5) == 3.0
    assert product_if_all_numbers(2, "x") is None
    print("08_built_in_functions: ок")
