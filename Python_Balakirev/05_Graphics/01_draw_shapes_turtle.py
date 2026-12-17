"""
Рисование геометрических фигур с помощью модуля turtle
Модуль turtle - это встроенная библиотека Python для создания простой графики
"""

import turtle
import math

# Настройка экрана
screen = turtle.Screen()
screen.title("Рисование фигур: Треугольник, Квадрат и Круг")
screen.bgcolor("white")
screen.setup(width=800, height=600)

# Создание "черепашки" для рисования
pen = turtle.Turtle()
pen.speed(2)  # Скорость рисования (1-10, 0 - самая быстрая)
pen.width(2)  # Толщина линии


def draw_triangle(x, y, side_length, color="blue"):
    """
    Рисует равносторонний треугольник
    
    Параметры:
    - x, y: координаты левого нижнего угла
    - side_length: длина стороны треугольника
    - color: цвет заливки
    """
    pen.penup()  # Поднять перо (не рисовать при перемещении)
    pen.goto(x, y)  # Переместиться в начальную точку
    pen.pendown()  # Опустить перо (начать рисование)
    
    pen.fillcolor(color)
    pen.begin_fill()  # Начать заливку цветом
    
    # Рисуем три стороны треугольника
    for _ in range(3):
        pen.forward(side_length)  # Двигаться вперёд
        pen.left(120)  # Повернуть на 120 градусов (360/3 = 120)
    
    pen.end_fill()  # Закончить заливку


def draw_square(x, y, side_length, color="red"):
    """
    Рисует квадрат
    
    Параметры:
    - x, y: координаты левого нижнего угла
    - side_length: длина стороны квадрата
    - color: цвет заливки
    """
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    
    pen.fillcolor(color)
    pen.begin_fill()
    
    # Рисуем четыре стороны квадрата
    for _ in range(4):
        pen.forward(side_length)
        pen.left(90)  # Повернуть на 90 градусов (360/4 = 90)
    
    pen.end_fill()


def draw_circle(x, y, radius, color="green"):
    """
    Рисует круг
    
    Параметры:
    - x, y: координаты центра круга
    - radius: радиус круга
    - color: цвет заливки
    """
    pen.penup()
    # Для рисования круга нужно переместиться на радиус вниз от центра
    pen.goto(x, y - radius)
    pen.pendown()
    
    pen.fillcolor(color)
    pen.begin_fill()
    
    pen.circle(radius)  # Встроенная функция для рисования круга
    
    pen.end_fill()


def add_text(x, y, text, font_size=12):
    """
    Добавляет текстовую подпись
    
    Параметры:
    - x, y: координаты текста
    - text: текст для отображения
    - font_size: размер шрифта
    """
    pen.penup()
    pen.goto(x, y)
    pen.pendown()
    pen.write(text, align="center", font=("Arial", font_size, "normal"))


# ========== ОСНОВНАЯ ПРОГРАММА ==========

print("Программа начала рисование фигур...")
print("Ожидайте завершения отрисовки на экране.")

# Рисуем треугольник слева
draw_triangle(-250, -50, 100, "lightblue")
add_text(-200, -100, "Треугольник", 14)

# Рисуем квадрат в центре
draw_square(-50, -50, 100, "lightcoral")
add_text(0, -100, "Квадрат", 14)

# Рисуем круг справа
draw_circle(200, 0, 50, "lightgreen")
add_text(200, -100, "Круг", 14)

# Добавляем заголовок
pen.penup()
pen.goto(0, 200)
pen.pendown()
pen.write("Геометрические фигуры", align="center", 
          font=("Arial", 20, "bold"))

# Скрываем черепашку
pen.hideturtle()

print("\n[OK] Рисование завершено!")
print("Закройте окно, чтобы завершить программу.")

# Оставляем окно открытым до закрытия пользователем
turtle.done()
