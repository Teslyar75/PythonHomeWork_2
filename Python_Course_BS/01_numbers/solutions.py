# Решения задач (01_numbers) — см. TASKS.md
import math


def circle_area(radius: float) -> float:
    return math.pi * radius ** 2


def even_odd(n: int) -> str:
    return "even" if n % 2 == 0 else "odd"


def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def minutes_to_hm(total_minutes: int) -> tuple[int, int]:
    return divmod(total_minutes, 60)


if __name__ == "__main__":
    assert abs(circle_area(1) - math.pi) < 1e-9
    assert even_odd(4) == "even" and even_odd(3) == "odd"
    assert clamp(5, 0, 10) == 5 and clamp(-1, 0, 10) == 0 and clamp(99, 0, 10) == 10
    assert minutes_to_hm(125) == (2, 5)
    print("01_numbers: ок")
