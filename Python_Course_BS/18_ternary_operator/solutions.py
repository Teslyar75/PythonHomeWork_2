# Решения задач (18_ternary_operator) — см. TASKS.md


def even_odd_label(n: int) -> str:
    return "even" if n % 2 == 0 else "odd"


def max_two(a: int, b: int) -> int:
    return a if a > b else b


def clamp(value: int, low: int, high: int) -> int:
    return high if (low if value < low else value) > high else (low if value < low else value)


def http_bucket(code: int) -> str:
    return "2xx" if 200 <= code < 300 else ("4xx" if 400 <= code < 500 else "other")


def plural_suffix_en(count: int) -> str:
    return "" if count == 1 else "s"


if __name__ == "__main__":
    assert even_odd_label(4) == "even"
    assert even_odd_label(7) == "odd"
    assert even_odd_label(0) == "even"

    assert max_two(3, 9) == 9
    assert max_two(10, 2) == 10
    assert max_two(5, 5) == 5

    assert clamp(5, 0, 10) == 5
    assert clamp(-3, 0, 10) == 0
    assert clamp(100, 0, 10) == 10

    assert http_bucket(200) == "2xx"
    assert http_bucket(404) == "4xx"
    assert http_bucket(500) == "other"
    assert http_bucket(199) == "other"

    assert plural_suffix_en(1) == ""
    assert plural_suffix_en(0) == "s"
    assert plural_suffix_en(2) == "s"

    print("18_ternary_operator: ок")
