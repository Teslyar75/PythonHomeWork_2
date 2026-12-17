# Решения задач (16_pep8_style) — см. TASKS.md
# Задачи 1–3 — в основном рефакторинг по соглашению; ниже эталонные варианты.


# 1) Было: UserName = "alice" (имя переменной как CamelCase — не для переменных)
user_name = "alice"


# 2) Было: b=3+4 и список без пробелов
b = 3 + 4
nums = [1, 2, 3]


# 3) Комментарий с пробелом после #
def fetch_data():
    # Возвращает пустой список-заглушку данных.
    return []


# Задача 4 — выполняется вручную в терминале: ruff check solutions.py

if __name__ == "__main__":
    assert user_name == "alice"
    assert b == 7
    assert fetch_data() == []
    print("16_pep8_style: ок")
