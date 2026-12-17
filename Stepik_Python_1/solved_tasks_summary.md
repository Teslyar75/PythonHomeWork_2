# Конспект решённых задач - Stepik Python

## 1. Три последовательных числа
**Задача:** Вывести три последовательных числа, начиная с введённого.

```python
a = int(input())
b = a + 1
c = a + 2

print(a)
print(b)
print(c)
```

---

## 2. Стоимость покупки (три компьютера)
**Задача:** Вычислить стоимость трёх компьютеров по стоимости компонентов одного.

```python
monitor = int(input())
block = int(input())
keyboard = int(input())
mouse = int(input())

one_computer = monitor + block + keyboard + mouse
three_computers = one_computer * 3

print(three_computers)
```

---

## 3. Значение математического выражения
**Задача:** Вычислить 3(a + b)³ + 275b² - 127a - 41

```python
a = int(input())
b = int(input())

result = 3 * (a + b) * (a + b) * (a + b) + 275 * b * b - 127 * a - 41

print(result)
```

---

## 4. Арифметическая прогрессия
**Задача:** Найти n-ый член арифметической прогрессии: aₙ = a₁ + d(n - 1)

```python
a1 = int(input())
d = int(input())
n = int(input())

an = a1 + d * (n - 1)

print(an)
```

---

## 5. Танос и выжившие
**Задача:** Вычислить количество выживших после щелчка Таноса (половина населения, округление вверх для нечётных).

```python
n = int(input())
survived = (n + 1) // 2
print(survived)
```

---

## 6. Перестановки цифр трёхзначного числа
**Задача:** Вывести все перестановки цифр трёхзначного числа.

```python
num = int(input())

a = num // 100
b = (num // 10) % 10
c = num % 10

print(a, b, c, sep="")
print(a, c, b, sep="")
print(b, a, c, sep="")
print(b, c, a, sep="")
print(c, a, b, sep="")
print(c, b, a, sep="")
```

---

## 7. Количество дней в месяце
**Задача:** Определить количество дней в невисокосном году.

```python
month = int(input())

if month == 2:
    print(28)
elif month in (4, 6, 9, 11):
    print(30)
else:
    print(31)
```

---

## 8. Калькулятор
**Задача:** Реализовать простой калькулятор с проверкой деления на ноль.

```python
a = int(input())
b = int(input())
op = input()

if op == '+':
    print(a + b)
elif op == '-':
    print(a - b)
elif op == '*':
    print(a * b)
elif op == '/':
    if b == 0:
        print('На ноль делить нельзя!')
    else:
        print(a / b)
else:
    print('Неверная операция')
```

---

## 9. Цветовой микшер
**Задача:** Смешать два основных цвета.

```python
color1 = input()
color2 = input()

if (color1 != 'красный' and color1 != 'синий' and color1 != 'желтый') or (color2 != 'красный' and color2 != 'синий' and color2 != 'желтый'):
    print('ошибка цвета')
elif color1 == color2:
    print(color1)
elif (color1 == 'красный' and color2 == 'синий') or (color1 == 'синий' and color2 == 'красный'):
    print('фиолетовый')
elif (color1 == 'красный' and color2 == 'желтый') or (color1 == 'желтый' and color2 == 'красный'):
    print('оранжевый')
else:
    print('зеленый')
```

---

## 10. Рулетка
**Задача:** Определить цвет кармана на рулетке по номеру.

```python
pocket = int(input())

if pocket < 0 or pocket > 36:
    print('ошибка ввода')
elif pocket == 0:
    print('зеленый')
elif 1 <= pocket <= 10:
    if pocket % 2 == 1:
        print('красный')
    else:
        print('черный')
elif 11 <= pocket <= 18:
    if pocket % 2 == 1:
        print('черный')
    else:
        print('красный')
elif 19 <= pocket <= 28:
    if pocket % 2 == 1:
        print('красный')
    else:
        print('черный')
else:  # 29-36
    if pocket % 2 == 1:
        print('черный')
    else:
        print('красный')
```

---

## 11. Пересечение отрезков
**Задача:** Найти пересечение двух отрезков.

```python
a1 = int(input())
b1 = int(input())
a2 = int(input())
b2 = int(input())

if a1 > a2:
    left = a1
else:
    left = a2

if b1 < b2:
    right = b1
else:
    right = b2

if left > right:
    print('пустое множество')
elif left == right:
    print(left)
else:
    print(left, right)
```

---

## 12. Цвет клеток шахматной доски
**Задача:** Определить, одного ли цвета две клетки шахматной доски.

```python
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

if (x1 + y1) % 2 == (x2 + y2) % 2:
    print('YES')
else:
    print('NO')
```

---

## 13. Ход короля
**Задача:** Может ли король попасть с одной клетки на другую за один ход.

```python
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

if -1 <= x1 - x2 <= 1 and -1 <= y1 - y2 <= 1:
    print("YES")
else:
    print("NO")
```

---

## 14. Ход слона
**Задача:** Может ли слон попасть с одной клетки на другую за один ход.

```python
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

dx = x1 - x2
dy = y1 - y2

if dx * dx == dy * dy:
    print('YES')
else:
    print('NO')
```

---

## 15. Ход коня
**Задача:** Может ли конь попасть с одной клетки на другую за один ход.

```python
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

dx = x1 - x2
dy = y1 - y2

if (dx * dx == 4 and dy * dy == 1) or (dx * dx == 1 and dy * dy == 4):
    print('YES')
else:
    print('NO')
```

---

## 16. Ход ферзя
**Задача:** Может ли ферзь попасть с одной клетки на другую за один ход.

```python
x1 = int(input())
y1 = int(input())
x2 = int(input())
y2 = int(input())

dx = x1 - x2
dy = y1 - y2

if x1 == x2 or y1 == y2 or dx * dx == dy * dy:
    print('YES')
else:
    print('NO')
```

---

## 17. Римские цифры
**Задача:** Вывести римскую цифру для числа от 1 до 10.

```python
num = int(input())

if num == 1:
    print('I')
elif num == 2:
    print('II')
elif num == 3:
    print('III')
elif num == 4:
    print('IV')
elif num == 5:
    print('V')
elif num == 6:
    print('VI')
elif num == 7:
    print('VII')
elif num == 8:
    print('VIII')
elif num == 9:
    print('IX')
elif num == 10:
    print('X')
else:
    print('ошибка')
```

---

## 18. Футбольная команда
**Задача:** Проверить, подходит ли претендент (девочка 10-15 лет).

```python
age = int(input())
gender = input()

if 10 <= age <= 15 and gender == 'f':
    print('YES')
else:
    print('NO')
```

---

## 19. Две старушки
**Задача:** Время встречи двух объектов, движущихся навстречу друг другу.

```python
S = float(input())
V1 = float(input())
V2 = float(input())

t = S / (V1 + V2)
print(t)
```

---

## 20. Обратное число
**Задача:** Вычислить обратное число (1/x).

```python
x = float(input())

if x == 0:
    print('Обратного числа не существует')
else:
    print(1 / x)
```

---

## 21. Возраст собаки
**Задача:** Вычислить возраст собаки в человеческих годах.

```python
n = int(input())

if n <= 2:
    age = n * 10.5
else:
    age = 2 * 10.5 + (n - 2) * 4

print(age)
```

---

## 22. Арифметическая прогрессия из строк
**Задача:** Проверить, образуют ли длины трёх строк арифметическую прогрессию.

```python
s1 = input()
s2 = input()
s3 = input()

len1 = len(s1)
len2 = len(s2)
len3 = len(s3)

if 2 * len1 == len2 + len3 or 2 * len2 == len1 + len3 or 2 * len3 == len1 + len2:
    print('YES')
else:
    print('NO')
```

---

## 23. Квадратное уравнение
**Задача:** Решить квадратное уравнение ax² + bx + c = 0.

```python
import math

a = float(input())
b = float(input())
c = float(input())

D = b ** 2 - 4 * a * c

if D < 0:
    print('Нет корней')
else:
    sqrt_D = math.sqrt(D)
    x1 = (-b - sqrt_D) / (2 * a)
    x2 = (-b + sqrt_D) / (2 * a)
    
    if x1 > x2:
        x1, x2 = x2, x1
    
    if x1 == x2:
        print(x1)
    else:
        print(x1)
        print(x2)
```

---

## 24. Площадь и длина окружности
**Задача:** Вычислить площадь круга и длину окружности.

```python
import math

R = float(input())

S = math.pi * R ** 2
C = 2 * math.pi * R

print(S)
print(C)
```

---

## 25. Пол и потолок числа
**Задача:** Вычислить ⌊x⌋ + ⌈x⌉.

```python
import math

x = float(input())
result = math.floor(x) + math.ceil(x)
print(result)
```

---

## 26. Евклидово расстояние
**Задача:** Вычислить расстояние между двумя точками.

```python
import math

x1 = float(input())
y1 = float(input())
x2 = float(input())
y2 = float(input())

distance = math.sqrt((x1 - x2) ** 2 + (y1 - y2) ** 2)
print(distance)
```

---

## 27. Площадь правильного многоугольника
**Задача:** Вычислить площадь правильного многоугольника.

```python
import math

n = int(input())
a = float(input())

S = (n * a ** 2) / (4 * math.tan(math.pi / n))
print(S)
```

---

## 28. Средние значения
**Задача:** Вычислить 4 вида средних значений.

```python
import math

a = float(input())
b = float(input())

arithmetic = (a + b) / 2
geometric = math.sqrt(a * b)
harmonic = (2 * a * b) / (a + b)
quadratic = math.sqrt((a ** 2 + b ** 2) / 2)

print(arithmetic)
print(geometric)
print(harmonic)
print(quadratic)
```

---

## ЦИКЛЫ FOR

## 29. Звёздный треугольник (обратный)
**Задача:** Вывести треугольник из звёздочек (от n до 1).

```python
n = int(input())

for i in range(n, 0, -1):
    print('*' * i)
```

---

## 30. Рост популяции
**Задача:** Вычислить размер популяции по дням с процентом роста.

```python
m = int(input())
p = int(input())
n = int(input())

population = m

for day in range(1, n + 1):
    print(day, population)
    population = population * (1 + p / 100)
```

---

## 31. Числа с условиями
**Задача:** Вывести числа от m до n, кратные 17, или оканчивающиеся на 9, или кратные 3 и 5.

```python
m = int(input())
n = int(input())

for i in range(m, n + 1):
    if i % 17 == 0 or i % 10 == 9 or (i % 3 == 0 and i % 5 == 0):
        print(i)
```

---

## 32. Куб оканчивается на 4 или 9
**Задача:** Подсчитать количество чисел, куб которых оканчивается на 4 или 9.

```python
a = int(input())
b = int(input())

count = 0
for i in range(a, b + 1):
    cube = i ** 3
    if cube % 10 == 4 or cube % 10 == 9:
        count = count + 1

print(count)
```

---

## 33. Сумма чисел с квадратом
**Задача:** Сумма чисел, квадрат которых оканчивается на 2, 5 или 8.

```python
n = int(input())

total = 0
for i in range(1, n + 1):
    square = i ** 2
    if square % 10 == 2 or square % 10 == 5 or square % 10 == 8:
        total = total + i

print(total)
```

---

## 34. Произведение ненулевых чисел
**Задача:** Вычислить произведение 10 чисел, исключая нули.

```python
product = 1

for i in range(10):
    num = int(input())
    if num != 0:
        product = product * num

print(product)
```

---

## 35. Знакочередующаяся сумма
**Задача:** Вычислить 1 - 2 + 3 - 4 + ... ± n.

```python
n = int(input())

total = 0
for i in range(1, n + 1):
    if i % 2 == 1:
        total = total + i
    else:
        total = total - i

print(total)
```

---

## ВАЖНЫЕ КОНЦЕПЦИИ

### Оператор % (остаток от деления)
- `i % 2 == 0` → число чётное
- `i % 2 == 1` → число нечётное
- `i % 10` → последняя цифра числа
- `i % 10 == 9` → число оканчивается на 9

### Извлечение цифр трёхзначного числа
```python
a = num // 100        # первая цифра (сотни)
b = (num // 10) % 10  # вторая цифра (десятки)
c = num % 10          # третья цифра (единицы)
```

### Целочисленное деление
- `//` — деление с отбрасыванием дробной части
- `23 // 7 = 3`
- `-123 // 10 = -13` (округление вниз!)

### range() с отрицательными числами
```python
range(-7, -3, 1)  # → -7, -6, -5, -4
range(10, 4, -1)  # → 10, 9, 8, 7, 6, 5
```

### Параметры print()
- `sep` — разделитель между аргументами (работает только при 2+ аргументах)
- `end` — символ окончания строки (по умолчанию '\n')

```python
print(1, 2, 3, sep='#')  # 1#2#3
print('Hello', end='!')  # Hello! (без перевода строки)
```

### Начальные значения для накопления
- **Для суммы:** `total = 0`
- **Для произведения:** `product = 1`
- **Для счётчика:** `counter = 0`

---

**Дата:** 4 января 2026
**Курс:** Stepik - Python для начинающих

