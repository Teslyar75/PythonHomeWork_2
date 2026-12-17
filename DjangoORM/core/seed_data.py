"""
Скрипт для заполнения базы данных тестовыми данными
"""
import os
import django

# Настройка Django окружения
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'modelsExample.settings')
django.setup()

from core.models import Product, Category, Task


def seed_products():
    """Заполнение базы тестовыми продуктами"""
    print("Создание продуктов...")
    
    Product.objects.create(
        name="product1",
        price=300,
        description='Lorem ipsum dolor sit amet consectetur adipisicing elit.'
    ).save()
    
    Product.objects.create(
        name="product2",
        price=543.6,
        description='Lorem ipsum dolor sit amet consectetur adipisicing elit.'
    ).save()
    
    Product.objects.create(
        name="product3",
        price=1500.34,
        description='Lorem ipsum dolor sit amet consectetur adipisicing elit.'
    ).save()
    
    print(f"Создано продуктов: {Product.objects.count()}")


def seed_categories():
    """Заполнение базы тестовыми категориями"""
    print("Создание категорий...")
    
    Category.objects.create(name="Электроника").save()
    Category.objects.create(name="Книги").save()
    Category.objects.create(name="Одежда").save()
    Category.objects.create(name="Продукты").save()
    
    print(f"Создано категорий: {Category.objects.count()}")


def seed_all():
    """Заполнение всей базы данных"""
    print("=" * 50)
    print("Начало заполнения базы данных...")
    print("=" * 50)
    
    seed_categories()
    seed_products()
    
    print("=" * 50)
    print("Заполнение базы данных завершено!")
    print("=" * 50)


if __name__ == "__main__":
    seed_all()
