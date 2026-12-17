"""
Примеры использования модуля math в Python
Модуль math предоставляет математические функции для работы с числами
"""

import math

rasdelitel = "─" * 70
print(rasdelitel)
print("МОДУЛЬ MATH - ПРИМЕРЫ ИСПОЛЬЗОВАНИЯ")
print(rasdelitel)

# ========== КОНСТАНТЫ ==========
print("\n1. МАТЕМАТИЧЕСКИЕ КОНСТАНТЫ")
print(rasdelitel)

print(f"π (pi) = {math.pi}")
print(f"e (число Эйлера) = {math.e}")
print(f"τ (tau, 2π) = {math.tau}")
print(f"∞ (бесконечность) = {math.inf}")
print(f"NaN (Not a Number) = {math.nan}")


# ========== ОКРУГЛЕНИЕ И МОДУЛЬ ==========
print("\n2. ОКРУГЛЕНИЕ И МОДУЛЬ")
print(rasdelitel)

# ceil - округление вверх
print(f"math.ceil(4.2) = {math.ceil(4.2)}")      # 5
print(f"math.ceil(-4.7) = {math.ceil(-4.7)}")    # -4

# floor - округление вниз
print(f"math.floor(4.8) = {math.floor(4.8)}")    # 4
print(f"math.floor(-4.2) = {math.floor(-4.2)}")  # -5

# trunc - отбрасывание дробной части
print(f"math.trunc(4.9) = {math.trunc(4.9)}")    # 4
print(f"math.trunc(-4.9) = {math.trunc(-4.9)}")  # -4

# fabs - абсолютное значение (всегда float)
print(f"math.fabs(-15.5) = {math.fabs(-15.5)}")  # 15.5

# modf - разделение на целую и дробную части
fractional, integer = math.modf(12.75)
print(f"math.modf(12.75) = дробная: {fractional}, целая: {integer}")


# ========== СТЕПЕНИ И КОРНИ ==========
print("\n3. СТЕПЕНИ И КОРНИ")
print(rasdelitel)

# sqrt - квадратный корень
print(f"math.sqrt(16) = {math.sqrt(16)}")        # 4.0
print(f"math.sqrt(2) = {math.sqrt(2):.5f}")      # 1.41421

# pow - возведение в степень
print(f"math.pow(2, 3) = {math.pow(2, 3)}")      # 8.0
print(f"math.pow(5, 2) = {math.pow(5, 2)}")      # 25.0

# exp - e в степени x
print(f"math.exp(1) = {math.exp(1):.5f}")        # e^1 = 2.71828
print(f"math.exp(2) = {math.exp(2):.5f}")        # e^2 = 7.38906

# expm1 - e^x - 1 (более точно для малых x)
print(f"math.expm1(0.001) = {math.expm1(0.001):.10f}")

# Корни разных степеней (в Python 3.11+)
if hasattr(math, 'cbrt'):
    print(f"math.cbrt(27) = {math.cbrt(27)}")    # кубический корень


# ========== ЛОГАРИФМЫ ==========
print("\n4. ЛОГАРИФМЫ")
print(rasdelitel)

# log - натуральный логарифм (ln)
print(f"math.log(math.e) = {math.log(math.e)}")  # 1.0
print(f"math.log(10) = {math.log(10):.5f}")      # 2.30259

# log с основанием
print(f"math.log(8, 2) = {math.log(8, 2)}")      # 3.0 (log₂8)
print(f"math.log(1000, 10) = {math.log(1000, 10)}")  # 3.0 (log₁₀1000)

# log10 - логарифм по основанию 10
print(f"math.log10(100) = {math.log10(100)}")    # 2.0
print(f"math.log10(1000) = {math.log10(1000)}")  # 3.0

# log2 - логарифм по основанию 2
print(f"math.log2(8) = {math.log2(8)}")          # 3.0
print(f"math.log2(1024) = {math.log2(1024)}")    # 10.0

# log1p - log(1 + x) (более точно для малых x)
print(f"math.log1p(0.001) = {math.log1p(0.001):.10f}")


# ========== ТРИГОНОМЕТРИЧЕСКИЕ ФУНКЦИИ ==========
print("\n5. ТРИГОНОМЕТРИЧЕСКИЕ ФУНКЦИИ (РАДИАНЫ)")
print(rasdelitel)

# sin - синус
print(f"math.sin(0) = {math.sin(0)}")            # 0.0
print(f"math.sin(math.pi/2) = {math.sin(math.pi/2):.1f}")  # 1.0
print(f"math.sin(math.pi) = {math.sin(math.pi):.10f}")     # ~0.0

# cos - косинус
print(f"math.cos(0) = {math.cos(0)}")            # 1.0
print(f"math.cos(math.pi) = {math.cos(math.pi):.1f}")      # -1.0

# tan - тангенс
print(f"math.tan(0) = {math.tan(0)}")            # 0.0
print(f"math.tan(math.pi/4) = {math.tan(math.pi/4):.5f}")  # 1.0

# Обратные тригонометрические функции
print(f"math.asin(0.5) = {math.asin(0.5):.5f}")  # arcsin
print(f"math.acos(0.5) = {math.acos(0.5):.5f}")  # arccos
print(f"math.atan(1) = {math.atan(1):.5f}")      # arctg = π/4

# atan2 - арктангенс y/x с учётом квадранта
print(f"math.atan2(1, 1) = {math.atan2(1, 1):.5f}")  # π/4


# ========== ГИПЕРБОЛИЧЕСКИЕ ФУНКЦИИ ==========
print("\n6. ГИПЕРБОЛИЧЕСКИЕ ФУНКЦИИ")
print(rasdelitel)

# sinh - гиперболический синус
print(f"math.sinh(0) = {math.sinh(0)}")          # 0.0
print(f"math.sinh(1) = {math.sinh(1):.5f}")      # 1.17520

# cosh - гиперболический косинус
print(f"math.cosh(0) = {math.cosh(0)}")          # 1.0
print(f"math.cosh(1) = {math.cosh(1):.5f}")      # 1.54308

# tanh - гиперболический тангенс
print(f"math.tanh(0) = {math.tanh(0)}")          # 0.0
print(f"math.tanh(1) = {math.tanh(1):.5f}")      # 0.76159

# Обратные гиперболические функции
print(f"math.asinh(1) = {math.asinh(1):.5f}")    # 0.88137
print(f"math.acosh(2) = {math.acosh(2):.5f}")    # 1.31696
print(f"math.atanh(0.5) = {math.atanh(0.5):.5f}")  # 0.54931


# ========== ПРЕОБРАЗОВАНИЕ ГРАДУСОВ И РАДИАНОВ ==========
print("\n7. ПРЕОБРАЗОВАНИЕ ГРАДУСОВ И РАДИАНОВ")
print(rasdelitel)

# radians - градусы в радианы
print(f"math.radians(180) = {math.radians(180):.5f}")  # π
print(f"math.radians(90) = {math.radians(90):.5f}")    # π/2
print(f"math.radians(45) = {math.radians(45):.5f}")    # π/4

# degrees - радианы в градусы
print(f"math.degrees(math.pi) = {math.degrees(math.pi):.1f}")      # 180.0
print(f"math.degrees(math.pi/2) = {math.degrees(math.pi/2):.1f}")  # 90.0

# Пример: вычисление синуса угла в градусах
angle_deg = 30
angle_rad = math.radians(angle_deg)
print(f"sin(30°) = {math.sin(angle_rad):.1f}")   # 0.5


# ========== СПЕЦИАЛЬНЫЕ ФУНКЦИИ ==========
print("\n8. СПЕЦИАЛЬНЫЕ ФУНКЦИИ")
print(rasdelitel)

# factorial - факториал
print(f"math.factorial(5) = {math.factorial(5)}")    # 120
print(f"math.factorial(0) = {math.factorial(0)}")    # 1
print(f"math.factorial(10) = {math.factorial(10)}")  # 3628800

# gcd - наибольший общий делитель
print(f"math.gcd(48, 18) = {math.gcd(48, 18)}")      # 6
print(f"math.gcd(100, 75) = {math.gcd(100, 75)}")    # 25

# lcm - наименьшее общее кратное (Python 3.9+)
if hasattr(math, 'lcm'):
    print(f"math.lcm(12, 18) = {math.lcm(12, 18)}")  # 36
    print(f"math.lcm(4, 6) = {math.lcm(4, 6)}")      # 12

# gamma - гамма функция
print(f"math.gamma(5) = {math.gamma(5)}")            # 24.0 (4!)
print(f"math.gamma(3.5) = {math.gamma(3.5):.5f}")    # 3.32335

# lgamma - натуральный логарифм гамма функции
print(f"math.lgamma(5) = {math.lgamma(5):.5f}")      # ln(24)


# ========== РАБОТА С ГИПОТЕНУЗОЙ И РАССТОЯНИЯМИ ==========
print("\n9. ВЫЧИСЛЕНИЕ РАССТОЯНИЙ")
print(rasdelitel)

# hypot - гипотенуза (√(x² + y²))
print(f"math.hypot(3, 4) = {math.hypot(3, 4)}")      # 5.0
print(f"math.hypot(5, 12) = {math.hypot(5, 12)}")    # 13.0

# hypot с несколькими аргументами (Python 3.8+)
print(f"math.hypot(1, 2, 2) = {math.hypot(1, 2, 2):.1f}")  # 3.0 (3D расстояние)

# dist - евклидово расстояние между точками (Python 3.8+)
if hasattr(math, 'dist'):
    point1 = (0, 0)
    point2 = (3, 4)
    print(f"math.dist({point1}, {point2}) = {math.dist(point1, point2)}")  # 5.0


# ========== ПРОВЕРКА ЗНАЧЕНИЙ ==========
print("\n10. ПРОВЕРКА ЗНАЧЕНИЙ")
print(rasdelitel)

# isfinite - конечное число
print(f"math.isfinite(100) = {math.isfinite(100)}")       # True
print(f"math.isfinite(math.inf) = {math.isfinite(math.inf)}")  # False

# isinf - бесконечность
print(f"math.isinf(math.inf) = {math.isinf(math.inf)}")   # True
print(f"math.isinf(100) = {math.isinf(100)}")             # False

# isnan - Not a Number
print(f"math.isnan(math.nan) = {math.isnan(math.nan)}")   # True
print(f"math.isnan(5.0) = {math.isnan(5.0)}")             # False

# isclose - примерное равенство чисел
print(f"math.isclose(1.0, 1.0001, rel_tol=0.01) = {math.isclose(1.0, 1.0001, rel_tol=0.01)}")  # True
print(f"math.isclose(1.0, 1.1, rel_tol=0.01) = {math.isclose(1.0, 1.1, rel_tol=0.01)}")        # False


# ========== КОМБИНАТОРИКА ==========
print("\n11. КОМБИНАТОРИКА")
print(rasdelitel)

# comb - число сочетаний C(n, k)
print(f"math.comb(5, 2) = {math.comb(5, 2)}")    # 10 (из 5 по 2)
print(f"math.comb(10, 3) = {math.comb(10, 3)}")  # 120

# perm - число размещений P(n, k)
print(f"math.perm(5, 2) = {math.perm(5, 2)}")    # 20
print(f"math.perm(10, 3) = {math.perm(10, 3)}")  # 720


# ========== РАБОТА С ДРОБНЫМИ ЧАСТЯМИ ==========
print("\n12. РАБОТА С ДРОБЯМИ И ОСТАТКАМИ")
print(rasdelitel)

# fmod - остаток от деления (для float)
print(f"math.fmod(7.5, 2.5) = {math.fmod(7.5, 2.5)}")    # 0.0
print(f"math.fmod(10, 3) = {math.fmod(10, 3)}")          # 1.0

# remainder - остаток IEEE (Python 3.7+)
if hasattr(math, 'remainder'):
    print(f"math.remainder(7, 3) = {math.remainder(7, 3)}")    # 1.0
    print(f"math.remainder(8, 3) = {math.remainder(8, 3)}")    # -1.0

# copysign - копирование знака
print(f"math.copysign(5, -1) = {math.copysign(5, -1)}")      # -5.0
print(f"math.copysign(-3, 10) = {math.copysign(-3, 10)}")    # 3.0


# ========== ПРАКТИЧЕСКИЕ ПРИМЕРЫ ==========
print("\n13. ПРАКТИЧЕСКИЕ ПРИМЕРЫ")
print(rasdelitel)

# Пример 1: Вычисление площади круга
radius = 5
area = math.pi * math.pow(radius, 2)
print(f"Площадь круга (r={radius}): {area:.2f}")

# Пример 2: Вычисление длины окружности
circumference = 2 * math.pi * radius
print(f"Длина окружности (r={radius}): {circumference:.2f}")

# Пример 3: Расстояние между двумя точками на плоскости
x1, y1 = 1, 2
x2, y2 = 4, 6
distance = math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2))
print(f"Расстояние между ({x1},{y1}) и ({x2},{y2}): {distance:.2f}")

# Пример 4: Преобразование полярных координат в декартовы
r_polar = 10
theta = math.radians(45)
x = r_polar * math.cos(theta)
y = r_polar * math.sin(theta)
print(f"Полярные (r={r_polar}, θ=45°) → Декартовы (x={x:.2f}, y={y:.2f})")

# Пример 5: Вычисление стандартного отклонения
data = [2, 4, 4, 4, 5, 5, 7, 9]
mean = sum(data) / len(data)
variance = sum((x - mean) ** 2 for x in data) / len(data)
std_dev = math.sqrt(variance)
print(f"Стандартное отклонение {data}: {std_dev:.2f}")

# Пример 6: Формула Герона для площади треугольника
a, b, c = 3, 4, 5
s = (a + b + c) / 2  # полупериметр
area_triangle = math.sqrt(s * (s - a) * (s - b) * (s - c))
print(f"Площадь треугольника (стороны {a},{b},{c}): {area_triangle:.2f}")

# Пример 7: Вычисление сложных процентов
principal = 1000  # начальная сумма
rate = 0.05       # 5% годовых
time = 10         # лет
amount = principal * math.exp(rate * time)
print(f"Сложные проценты: начальная сумма ${principal}, через {time} лет: ${amount:.2f}")

# Пример 8: Проверка теоремы Пифагора
def is_right_triangle(a, b, c):
    """Проверяет, является ли треугольник прямоугольным"""
    sides = sorted([a, b, c])
    return math.isclose(
        sides[0]**2 + sides[1]**2,
        sides[2]**2,
        rel_tol=1e-9
    )

print(f"Треугольник (3,4,5) прямоугольный? {is_right_triangle(3, 4, 5)}")
print(f"Треугольник (2,3,4) прямоугольный? {is_right_triangle(2, 3, 4)}")


print("\n" + rasdelitel)
print("[OK] ВСЕ ПРИМЕРЫ МОДУЛЯ MATH ВЫПОЛНЕНЫ УСПЕШНО!")
print(rasdelitel)
