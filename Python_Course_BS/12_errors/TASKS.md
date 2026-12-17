# Задачи: исключения

Файл с материалом: `methods_for_errors.py`

1. Напишите функцию `safe_divide(a, b)`: вернуть `a/b` или `None`, если `b == 0` (перехватите `ZeroDivisionError` **или** проверьте делитель заранее — выберите один стиль и придерживайтесь).
2. Напишите функцию `read_positive_int(s: str) -> int`: преобразовать строку в положительное целое; иначе выбросить `ValueError` с сообщением `"not a positive int"`.
3. Напишите класс `TooShortError(Exception)` и функцию `check_password(pwd: str)`: если длина `< 8`, выбросить `TooShortError`.
4. Напишите функцию `parse_two_ints(line: str) -> tuple[int, int]`: разбить строку по пробелам на две части и вернуть два `int`; при любой ошибке преобразования — `raise ValueError("expected two integers")` из `except`.
