"""
Рисование геометрических фигур с помощью библиотеки matplotlib
Matplotlib - профессиональная библиотека для визуализации данных
"""

import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Circle
import numpy as np

rasdelitel = "─" * 60

# Создание фигуры и осей для рисования
fig, ax = plt.subplots(figsize=(12, 6))
ax.set_xlim(0, 12)
ax.set_ylim(0, 6)
ax.set_aspect('equal')  # Одинаковый масштаб по осям
ax.axis('off')  # Скрыть оси координат

# Устанавливаем заголовок
fig.suptitle('Геометрические фигуры: Треугольник, Квадрат и Круг', 
             fontsize=16, fontweight='bold')


# ========== ФУНКЦИИ ДЛЯ РИСОВАНИЯ ФИГУР ==========

def draw_triangle(ax, x, y, side_length, color='blue', alpha=0.7):
    """
    Рисует равносторонний треугольник
    
    Параметры:
    - ax: оси для рисования
    - x, y: координаты левого нижнего угла
    - side_length: длина стороны
    - color: цвет заливки
    - alpha: прозрачность (0-1)
    """
    # Вычисляем высоту равностороннего треугольника
    height = side_length * np.sqrt(3) / 2
    
    # Координаты вершин треугольника
    vertices = [
        [x, y],                          # Левый нижний угол
        [x + side_length, y],            # Правый нижний угол
        [x + side_length / 2, y + height]  # Верхняя вершина
    ]
    
    # Создание многоугольника
    triangle = Polygon(vertices, closed=True, 
                              facecolor=color, 
                              edgecolor='black', 
                              linewidth=2,
                              alpha=alpha)
    ax.add_patch(triangle)
    
    # Добавление подписи
    center_x = x + side_length / 2
    center_y = y - 0.5
    ax.text(center_x, center_y, 'Треугольник', 
            ha='center', va='top', fontsize=12, fontweight='bold')
    
    return triangle


def draw_square(ax, x, y, side_length, color='red', alpha=0.7):
    """
    Рисует квадрат
    
    Параметры:
    - ax: оси для рисования
    - x, y: координаты левого нижнего угла
    - side_length: длина стороны
    - color: цвет заливки
    - alpha: прозрачность (0-1)
    """
    # Создание прямоугольника (квадрата)
    square = Rectangle((x, y), side_length, side_length,
                              facecolor=color,
                              edgecolor='black',
                              linewidth=2,
                              alpha=alpha)
    ax.add_patch(square)
    
    # Добавление подписи
    center_x = x + side_length / 2
    center_y = y - 0.5
    ax.text(center_x, center_y, 'Квадрат',
            ha='center', va='top', fontsize=12, fontweight='bold')
    
    return square


def draw_circle(ax, x, y, radius, color='green', alpha=0.7):
    """
    Рисует круг
    
    Параметры:
    - ax: оси для рисования
    - x, y: координаты центра
    - radius: радиус круга
    - color: цвет заливки
    - alpha: прозрачность (0-1)
    """
    # Создание круга
    circle = Circle((x, y), radius,
                           facecolor=color,
                           edgecolor='black',
                           linewidth=2,
                           alpha=alpha)
    ax.add_patch(circle)
    
    # Добавление подписи
    center_y = y - radius - 0.5
    ax.text(x, center_y, 'Круг',
            ha='center', va='top', fontsize=12, fontweight='bold')
    
    return circle


# ========== РИСОВАНИЕ ФИГУР ==========

print("Создание изображения с геометрическими фигурами...")

# Рисуем треугольник слева
triangle = draw_triangle(ax, x=1, y=1.5, side_length=2, 
                        color='skyblue', alpha=0.8)

# Рисуем квадрат в центре
square = draw_square(ax, x=5, y=1.5, side_length=2, 
                    color='lightcoral', alpha=0.8)

# Рисуем круг справа
circle = draw_circle(ax, x=10, y=2.5, radius=1, 
                    color='lightgreen', alpha=0.8)

# Добавляем информацию о фигурах
info_text = """
Свойства фигур:
• Треугольник (равносторонний): все стороны равны, все углы = 60°
• Квадрат: все стороны равны, все углы = 90°
• Круг: все точки равноудалены от центра на радиус
"""

ax.text(6, 5.5, info_text, ha='center', va='top', 
        fontsize=10, style='italic',
        bbox=dict(boxstyle='round', facecolor='wheat', alpha=0.5))

# ========== ДОПОЛНИТЕЛЬНАЯ ВЕРСИЯ С ВЫЧИСЛЕНИЯМИ ==========

# Создаём вторую фигуру с информацией о параметрах
fig2, ax2 = plt.subplots(figsize=(10, 8))
ax2.set_xlim(0, 10)
ax2.set_ylim(0, 12)
ax2.set_aspect('equal')
ax2.axis('off')

fig2.suptitle('Фигуры с параметрами', fontsize=16, fontweight='bold')

# Параметры фигур
side = 2
radius = 1

# Треугольник
draw_triangle(ax2, x=1, y=8, side_length=side, color='skyblue')
height_triangle = side * np.sqrt(3) / 2
area_triangle = (side ** 2 * np.sqrt(3)) / 4
perimeter_triangle = 3 * side
ax2.text(2, 7, f'Сторона: {side}\nВысота: {height_triangle:.2f}\n'
                f'Площадь: {area_triangle:.2f}\nПериметр: {perimeter_triangle:.1f}',
         fontsize=9, bbox=dict(boxstyle='round', facecolor='lightyellow'))

# Квадрат
draw_square(ax2, x=4, y=8, side_length=side, color='lightcoral')
area_square = side ** 2
perimeter_square = 4 * side
diagonal_square = side * np.sqrt(2)
ax2.text(5, 7, f'Сторона: {side}\nДиагональ: {diagonal_square:.2f}\n'
                f'Площадь: {area_square:.1f}\nПериметр: {perimeter_square:.1f}',
         fontsize=9, bbox=dict(boxstyle='round', facecolor='lightyellow'))

# Круг
draw_circle(ax2, x=8, y=9, radius=radius, color='lightgreen')
area_circle = np.pi * radius ** 2
circumference = 2 * np.pi * radius
ax2.text(8, 7, f'Радиус: {radius}\nДиаметр: {2*radius}\n'
                f'Площадь: {area_circle:.2f}\nДлина окр.: {circumference:.2f}',
         fontsize=9, bbox=dict(boxstyle='round', facecolor='lightyellow'))

# Формулы
formulas = """
ФОРМУЛЫ:

Треугольник (равносторонний):
  • Площадь = (a² × √3) / 4
  • Периметр = 3a
  • Высота = (a × √3) / 2

Квадрат:
  • Площадь = a²
  • Периметр = 4a
  • Диагональ = a × √2

Круг:
  • Площадь = πr²
  • Длина окружности = 2πr
  • Диаметр = 2r
"""

ax2.text(5, 5, formulas, ha='center', va='top', fontsize=9,
         family='monospace',
         bbox=dict(boxstyle='round', facecolor='lightblue', alpha=0.6))

print("[OK] Изображения созданы!")
print("\nОписание программы:")
print(rasdelitel)
print("Программа рисует три геометрические фигуры:")
print("1. Равносторонний треугольник")
print("2. Квадрат")
print("3. Круг")
print("\nИспользуется библиотека matplotlib для создания фигур.")
print("Первое окно: базовое отображение фигур")
print("Второе окно: фигуры с параметрами и формулами")
print(rasdelitel)

# Показываем оба окна
plt.show()
