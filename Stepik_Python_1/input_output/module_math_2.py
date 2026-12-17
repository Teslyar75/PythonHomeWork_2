from math import *
"""
Все функции модуля math принимают только числовые аргументы.
Но такой вариант  засоряет код и не является хорошим стилем программирования.
Поэтому лучше использовать импорт отдельных функций:
from math import sqrt, ceil, floor
number = sqrt(1331)
print("Квадратный корень из 1331:", number)
number2 = ceil(1331)
print("Округление вверх:", number2)
number3 = floor(1331)
print("Округление вниз:", number3)
"""
number = sqrt(1331)
print("Квадратный корень из 1331:", number)
number2 = ceil(1331)
print("Округление вверх:", number2)
number3 = floor(1331)
print("Округление вниз:", number3)
number4 = factorial(13)
print("Факториал 1331:", number4)
number5 = log(1331)
print("Натуральный логарифм 1331:", number5)
number6 = log10(1331)
print("Десятичный логарифм 1331:", number6)