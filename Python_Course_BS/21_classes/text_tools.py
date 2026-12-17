# text_tools.py — наш собственный модуль-пример
# ==============================================
# Этот файл импортируется из modules_guide.py, чтобы показать,
# как создать и подключить СВОЙ модуль.
#
# Любой .py-файл — уже модуль. Никакой магии не нужно.

PUNCTUATION = ".,!?;:"  # «константа» модуля (доступна как text_tools.PUNCTUATION)


def clean(text: str) -> str:
    """Убрать знаки препинания и лишние пробелы."""
    for char in PUNCTUATION:
        text = text.replace(char, "")
    return " ".join(text.split())


def word_count(text: str) -> int:
    """Посчитать количество слов в тексте."""
    return len(clean(text).split())


def _internal_helper() -> str:
    """Имя с подчёркиванием — намёк «это внутренняя кухня модуля».
    Технически импортировать можно, но не стоит."""
    return "не для внешнего использования"


# Код для самопроверки модуля. Выполнится ТОЛЬКО при запуске
# `python text_tools.py`, но НЕ при импорте (см. modules_guide.py, раздел 5).
if __name__ == "__main__":
    sample = "Привет, мир! Как дела?"
    print("Тест clean():", clean(sample))
    print("Тест word_count():", word_count(sample))
