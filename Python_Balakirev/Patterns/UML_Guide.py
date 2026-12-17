"""
UML (Unified Modeling Language) - Унифицированный язык моделирования

UML - это стандартный язык для визуализации, спецификации, конструирования и
документирования артефактов программных систем. UML позволяет создавать модели
системы на разных уровнях абстракции.

Основные цели UML:
    - Визуализация: создание визуальных моделей системы
    - Спецификация: точное описание системы
    - Конструирование: генерация кода из моделей
    - Документирование: создание документации системы

Типы диаграмм UML:
    1. Структурные диаграммы (Structural Diagrams):
       - Диаграмма классов (Class Diagram)
       - Диаграмма компонентов (Component Diagram)
       - Диаграмма развертывания (Deployment Diagram)
       - Диаграмма объектов (Object Diagram)
       - Диаграмма пакетов (Package Diagram)
       - Диаграмма композитной структуры (Composite Structure Diagram)
    
    2. Поведенческие диаграммы (Behavioral Diagrams):
       - Диаграмма вариантов использования (Use Case Diagram)
       - Диаграмма последовательности (Sequence Diagram)
       - Диаграмма состояний (State Diagram)
       - Диаграмма активности (Activity Diagram)
       - Диаграмма коммуникации (Communication Diagram)
       - Диаграмма временных диаграмм (Timing Diagram)
       - Диаграмма обзора взаимодействия (Interaction Overview Diagram)

В этом файле представлены примеры кода, соответствующие основным концепциям UML.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Optional
from enum import Enum
from datetime import datetime


# ============================================================================
# 1. ДИАГРАММА КЛАССОВ (CLASS DIAGRAM)
# ============================================================================

"""
Диаграмма классов показывает структуру системы, классы, их атрибуты, методы
и отношения между классами.

Основные элементы:
    - Класс: прямоугольник с именем класса
    - Атрибуты: переменные класса
    - Методы: функции класса
    - Отношения: наследование, ассоциация, агрегация, композиция, зависимость
"""


# Пример 1: Простая диаграмма классов
class Person:
    """
    UML Class Diagram:
    
    ┌─────────────┐
    │   Person    │
    ├─────────────┤
    │ - name: str │
    │ - age: int  │
    ├─────────────┤
    │ + get_info()│
    └─────────────┘
    """
    
    def __init__(self, name: str, age: int):
        self.name = name      # Атрибут (private: -)
        self.age = age        # Атрибут (private: -)
    
    def get_info(self) -> str:  # Метод (public: +)
        return f"{self.name}, {self.age} лет"


# Пример 2: Наследование (Inheritance)
class Employee(Person):
    """
    UML Class Diagram с наследованием:
    
    ┌─────────────┐
    │   Person    │
    └──────┬──────┘
           │ (наследование)
           │
    ┌──────▼──────┐
    │  Employee   │
    ├─────────────┤
    │ - salary    │
    ├─────────────┤
    │ + work()    │
    └─────────────┘
    """
    
    def __init__(self, name: str, age: int, salary: float):
        super().__init__(name, age)
        self.salary = salary
    
    def work(self):
        return f"{self.name} работает"


# Пример 3: Ассоциация (Association)
class Department:
    """
    UML Class Diagram с ассоциацией:
    
    ┌─────────────┐        ┌──────────────┐
    │  Employee   │◄───────│  Department  │
    └─────────────┘        └──────────────┘
        1..*                     1
    
    Ассоциация: один отдел может иметь много сотрудников
    """
    
    def __init__(self, name: str):
        self.name = name
        self.employees: List[Employee] = []  # Ассоциация: список сотрудников
    
    def add_employee(self, employee: Employee):
        """Добавляет сотрудника в отдел (ассоциация)"""
        self.employees.append(employee)
    
    def get_employees(self) -> List[Employee]:
        return self.employees


# Пример 4: Агрегация (Aggregation) - "часть-целое", часть может существовать отдельно
class Project:
    """
    UML Class Diagram с агрегацией:
    
    ┌─────────────┐        ┌──────────────┐
    │  Employee   │◄───────│   Project    │
    └─────────────┘        └──────────────┘
        0..*                  1
        (пустой ромб)
    
    Агрегация: проект состоит из сотрудников, но сотрудники могут существовать
    без проекта (связь слабее, чем композиция)
    """
    
    def __init__(self, name: str):
        self.name = name
        self.team: List[Employee] = []  # Агрегация: команда проекта
    
    def add_team_member(self, employee: Employee):
        """Добавляет участника команды (агрегация)"""
        self.team.append(employee)


# Пример 5: Композиция (Composition) - "часть-целое", часть не может существовать отдельно
class Car:
    """
    UML Class Diagram с композицией:
    
    ┌─────────────┐        ┌──────────────┐
    │    Engine   │◄───────│     Car      │
    └─────────────┘        └──────────────┘
        1                     1
        (заполненный ромб)
    
    Композиция: двигатель является частью автомобиля и не может существовать
    без него (связь сильнее, чем агрегация)
    """
    
    def __init__(self, brand: str):
        self.brand = brand
        self.engine = Engine()  # Композиция: двигатель создается вместе с автомобилем
    
    def start(self):
        return self.engine.start()


class Engine:
    """Двигатель - часть автомобиля (композиция)"""
    
    def start(self):
        return "Двигатель запущен"


# Пример 6: Зависимость (Dependency) - один класс использует другой
class ReportGenerator:
    """
    UML Class Diagram с зависимостью:
    
    ┌─────────────┐        ┌──────────────┐
    │  Employee   │◄───────│ReportGenerator│
    └─────────────┘        └──────────────┘
        (пунктирная стрелка)
    
    Зависимость: ReportGenerator использует Employee, но не хранит его
    """
    
    @staticmethod
    def generate_report(employee: Employee) -> str:
        """Генерирует отчет о сотруднике (зависимость)"""
        return f"Отчет: {employee.get_info()}"


# Пример 7: Интерфейс и реализация
class Drawable(ABC):
    """
    UML Class Diagram с интерфейсом:
    
    ┌─────────────┐
    │  <<interface>>│
    │   Drawable   │
    ├─────────────┤
    │ + draw()    │
    └──────┬──────┘
           │ (реализация)
           │
    ┌──────▼──────┐
    │   Circle    │
    └─────────────┘
    """
    
    @abstractmethod
    def draw(self):
        """Интерфейс для рисования"""
        pass


class Circle(Drawable):
    """Круг реализует интерфейс Drawable"""
    
    def __init__(self, radius: float):
        self.radius = radius
    
    def draw(self):
        return f"Рисую круг радиусом {self.radius}"


# ============================================================================
# 2. ДИАГРАММА ПОСЛЕДОВАТЕЛЬНОСТИ (SEQUENCE DIAGRAM)
# ============================================================================

"""
Диаграмма последовательности показывает взаимодействие между объектами
во времени, порядок вызовов методов.

Пример диаграммы последовательности для процесса покупки:

    Customer    OrderService    PaymentService    InventoryService
       │              │               │                 │
       │──create()───►│               │                 │
       │              │──validate()──►│                 │
       │              │               │                 │
       │              │──check()───────────────────────►│
       │              │◄──────────────┼─────────────────│
       │              │               │                 │
       │              │──process()───►│                 │
       │              │◄──────────────│                 │
       │◄─result──────│               │                 │
"""


class Customer:
    """Клиент - инициирует процесс покупки"""
    
    def __init__(self, name: str):
        self.name = name
    
    def make_purchase(self, order_service: 'OrderService', items: List[str]):
        """Клиент делает покупку (начало последовательности)"""
        print(f"{self.name} инициирует покупку")
        return order_service.create_order(self, items)


class OrderService:
    """Сервис заказов - координирует процесс"""
    
    def __init__(self):
        self.payment_service = PaymentService()
        self.inventory_service = InventoryService()
    
    def create_order(self, customer: Customer, items: List[str]) -> str:
        """Создает заказ (последовательность вызовов)"""
        print("OrderService: Создание заказа...")
        
        # Шаг 1: Проверка наличия товаров
        if not self.inventory_service.check_availability(items):
            return "Товары недоступны"
        
        # Шаг 2: Обработка платежа
        payment_result = self.payment_service.process_payment(customer.name, 1000)
        
        if payment_result:
            return f"Заказ создан успешно для {customer.name}"
        else:
            return "Ошибка оплаты"


class PaymentService:
    """Сервис платежей - обрабатывает платежи"""
    
    def process_payment(self, customer_name: str, amount: float) -> bool:
        """Обрабатывает платеж"""
        print(f"PaymentService: Обработка платежа {amount} для {customer_name}")
        return True


class InventoryService:
    """Сервис склада - проверяет наличие товаров"""
    
    def check_availability(self, items: List[str]) -> bool:
        """Проверяет наличие товаров"""
        print(f"InventoryService: Проверка наличия товаров: {items}")
        return True


def example_sequence_diagram():
    """Демонстрация диаграммы последовательности"""
    print("\n" + "=" * 70)
    print("ДИАГРАММА ПОСЛЕДОВАТЕЛЬНОСТИ")
    print("=" * 70)
    
    customer = Customer("Иван")
    order_service = OrderService()
    
    result = customer.make_purchase(order_service, ["Товар1", "Товар2"])
    print(f"Результат: {result}")


# ============================================================================
# 3. ДИАГРАММА СОСТОЯНИЙ (STATE DIAGRAM)
# ============================================================================

"""
Диаграмма состояний показывает жизненный цикл объекта, переходы между
состояниями в ответ на события.

Пример диаграммы состояний для заказа:

    [new] ──create()──► [pending] ──pay()──► [paid] ──ship()──► [shipped]
                                                                    │
                                                                    │ deliver()
                                                                    ▼
                                                               [delivered]
"""


class OrderState(Enum):
    """Состояния заказа"""
    NEW = "new"
    PENDING = "pending"
    PAID = "paid"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order:
    """
    Заказ с диаграммой состояний:
    
    Состояния и переходы:
    - new → pending (при создании)
    - pending → paid (при оплате)
    - paid → shipped (при отправке)
    - shipped → delivered (при доставке)
    - любое → cancelled (при отмене)
    """
    
    def __init__(self, order_id: int):
        self.order_id = order_id
        self.state = OrderState.NEW
    
    def create(self):
        """Создание заказа: new → pending"""
        if self.state == OrderState.NEW:
            self.state = OrderState.PENDING
            print(f"Заказ {self.order_id}: создан → ожидает оплаты")
        else:
            raise ValueError("Заказ уже создан")
    
    def pay(self):
        """Оплата заказа: pending → paid"""
        if self.state == OrderState.PENDING:
            self.state = OrderState.PAID
            print(f"Заказ {self.order_id}: оплачен")
        else:
            raise ValueError("Заказ не может быть оплачен в текущем состоянии")
    
    def ship(self):
        """Отправка заказа: paid → shipped"""
        if self.state == OrderState.PAID:
            self.state = OrderState.SHIPPED
            print(f"Заказ {self.order_id}: отправлен")
        else:
            raise ValueError("Заказ не может быть отправлен без оплаты")
    
    def deliver(self):
        """Доставка заказа: shipped → delivered"""
        if self.state == OrderState.SHIPPED:
            self.state = OrderState.DELIVERED
            print(f"Заказ {self.order_id}: доставлен")
        else:
            raise ValueError("Заказ не может быть доставлен")
    
    def cancel(self):
        """Отмена заказа: любое состояние → cancelled"""
        if self.state != OrderState.DELIVERED:
            self.state = OrderState.CANCELLED
            print(f"Заказ {self.order_id}: отменен")
        else:
            raise ValueError("Доставленный заказ нельзя отменить")


def example_state_diagram():
    """Демонстрация диаграммы состояний"""
    print("\n" + "=" * 70)
    print("ДИАГРАММА СОСТОЯНИЙ")
    print("=" * 70)
    
    order = Order(12345)
    order.create()
    order.pay()
    order.ship()
    order.deliver()


# ============================================================================
# 4. ДИАГРАММА АКТИВНОСТИ (ACTIVITY DIAGRAM)
# ============================================================================

"""
Диаграмма активности показывает поток операций (workflow), похожа на блок-схему.
Показывает последовательность действий, условия, параллельные процессы.

Пример диаграммы активности для обработки заказа:

    [Начало] → [Получить заказ] → {Товар есть?}
                                      │
                    ┌─────────────────┴─────────────────┐
                    │ Да                                │ Нет
                    ▼                                   ▼
            [Резервировать]                    [Уведомить клиента]
                    │                                   │
                    └─────────────────┬─────────────────┘
                                      ▼
                              [Обработать платеж]
                                      │
                              {Платеж успешен?}
                                      │
                    ┌─────────────────┴─────────────────┐
                    │ Да                                │ Нет
                    ▼                                   ▼
            [Отправить товар]                    [Отменить заказ]
                    │                                   │
                    └─────────────────┬─────────────────┘
                                      ▼
                                  [Конец]
"""


class OrderProcessor:
    """Процессор заказов - реализует диаграмму активности"""
    
    def __init__(self):
        self.inventory = {"Товар1": 10, "Товар2": 5}
    
    def process_order(self, order_id: int, item: str, quantity: int) -> str:
        """
        Обрабатывает заказ согласно диаграмме активности.
        Показывает поток операций с условиями и ветвлениями.
        """
        print(f"\n[Начало] Обработка заказа {order_id}")
        
        # Действие 1: Получить заказ
        print(f"[Получить заказ] Заказ: {item}, количество: {quantity}")
        
        # Условие: Товар есть?
        if self.check_availability(item, quantity):
            print("[Условие] Товар есть в наличии")
            
            # Действие: Резервировать
            self.reserve_item(item, quantity)
            print(f"[Резервировать] Зарезервировано: {item} x {quantity}")
            
            # Действие: Обработать платеж
            payment_success = self.process_payment(order_id, 1000)
            
            # Условие: Платеж успешен?
            if payment_success:
                print("[Условие] Платеж успешен")
                # Действие: Отправить товар
                self.ship_item(order_id, item, quantity)
                print(f"[Отправить товар] Заказ {order_id} отправлен")
                return "Заказ обработан успешно"
            else:
                print("[Условие] Платеж не прошел")
                # Действие: Отменить заказ
                self.cancel_order(order_id)
                print(f"[Отменить заказ] Заказ {order_id} отменен")
                return "Заказ отменен из-за ошибки платежа"
        else:
            print("[Условие] Товар отсутствует")
            # Действие: Уведомить клиента
            self.notify_customer(order_id, "Товар отсутствует")
            print(f"[Уведомить клиента] Клиент уведомлен о недоступности товара")
            return "Товар недоступен"
    
    def check_availability(self, item: str, quantity: int) -> bool:
        """Проверяет наличие товара"""
        return self.inventory.get(item, 0) >= quantity
    
    def reserve_item(self, item: str, quantity: int):
        """Резервирует товар"""
        self.inventory[item] -= quantity
    
    def process_payment(self, order_id: int, amount: float) -> bool:
        """Обрабатывает платеж"""
        return True  # Упрощенная реализация
    
    def ship_item(self, order_id: int, item: str, quantity: int):
        """Отправляет товар"""
        pass
    
    def cancel_order(self, order_id: int):
        """Отменяет заказ"""
        pass
    
    def notify_customer(self, order_id: int, message: str):
        """Уведомляет клиента"""
        pass


def example_activity_diagram():
    """Демонстрация диаграммы активности"""
    print("\n" + "=" * 70)
    print("ДИАГРАММА АКТИВНОСТИ")
    print("=" * 70)
    
    processor = OrderProcessor()
    processor.process_order(123, "Товар1", 2)


# ============================================================================
# 5. ДИАГРАММА ВАРИАНТОВ ИСПОЛЬЗОВАНИЯ (USE CASE DIAGRAM)
# ============================================================================

"""
Диаграмма вариантов использования показывает взаимодействие между актерами
(пользователями системы) и вариантами использования (функциями системы).

Пример диаграммы вариантов использования для системы библиотеки:

                    ┌─────────────────────┐
                    │   Библиотека        │
                    │                     │
    ┌───────────┐   │  ┌──────────────┐  │
    │ Читатель  │───┼─►│ Взять книгу  │  │
    └───────────┘   │  └──────────────┘  │
                    │  ┌──────────────┐  │
    ┌───────────┐   │  │ Вернуть книгу│  │
    │ Библиотекарь│──┼─►│ Поиск книги │  │
    └───────────┘   │  │ Добавить книгу│ │
                    │  └──────────────┘  │
                    └─────────────────────┘
"""


class Reader:
    """Актер: Читатель"""
    
    def __init__(self, name: str):
        self.name = name
    
    def borrow_book(self, library: 'Library', book_title: str):
        """Вариант использования: Взять книгу"""
        return library.lend_book(self, book_title)
    
    def return_book(self, library: 'Library', book_title: str):
        """Вариант использования: Вернуть книгу"""
        return library.accept_return(self, book_title)


class Librarian:
    """Актер: Библиотекарь"""
    
    def __init__(self, name: str):
        self.name = name
    
    def add_book(self, library: 'Library', book_title: str):
        """Вариант использования: Добавить книгу"""
        return library.add_new_book(book_title)
    
    def search_book(self, library: 'Library', book_title: str):
        """Вариант использования: Поиск книги"""
        return library.search(book_title)


class Library:
    """Система: Библиотека с вариантами использования"""
    
    def __init__(self):
        self.books: Dict[str, int] = {}  # Название: количество
        self.borrowed: Dict[str, str] = {}  # Название: читатель
    
    def add_new_book(self, book_title: str):
        """Вариант использования: Добавить книгу (для библиотекаря)"""
        self.books[book_title] = self.books.get(book_title, 0) + 1
        print(f"Книга '{book_title}' добавлена в библиотеку")
    
    def lend_book(self, reader: Reader, book_title: str):
        """Вариант использования: Взять книгу (для читателя)"""
        if self.books.get(book_title, 0) > 0:
            self.books[book_title] -= 1
            self.borrowed[book_title] = reader.name
            print(f"Читатель {reader.name} взял книгу '{book_title}'")
            return True
        else:
            print(f"Книга '{book_title}' недоступна")
            return False
    
    def accept_return(self, reader: Reader, book_title: str):
        """Вариант использования: Вернуть книгу (для читателя)"""
        if self.borrowed.get(book_title) == reader.name:
            self.books[book_title] = self.books.get(book_title, 0) + 1
            del self.borrowed[book_title]
            print(f"Читатель {reader.name} вернул книгу '{book_title}'")
            return True
        else:
            print(f"Читатель {reader.name} не брал книгу '{book_title}'")
            return False
    
    def search(self, book_title: str):
        """Вариант использования: Поиск книги (для библиотекаря)"""
        available = self.books.get(book_title, 0)
        print(f"Книга '{book_title}': доступно {available} экземпляров")
        return available > 0


def example_use_case_diagram():
    """Демонстрация диаграммы вариантов использования"""
    print("\n" + "=" * 70)
    print("ДИАГРАММА ВАРИАНТОВ ИСПОЛЬЗОВАНИЯ")
    print("=" * 70)
    
    library = Library()
    librarian = Librarian("Анна")
    reader = Reader("Иван")
    
    # Библиотекарь добавляет книги
    librarian.add_book(library, "Python для начинающих")
    librarian.add_book(library, "UML руководство")
    
    # Библиотекарь ищет книгу
    librarian.search_book(library, "Python для начинающих")
    
    # Читатель берет книгу
    reader.borrow_book(library, "Python для начинающих")
    
    # Читатель возвращает книгу
    reader.return_book(library, "Python для начинающих")


# ============================================================================
# 6. ДИАГРАММА КОМПОНЕНТОВ (COMPONENT DIAGRAM)
# ============================================================================

"""
Диаграмма компонентов показывает физическую структуру системы, компоненты
и их зависимости.

Пример диаграммы компонентов:

    ┌──────────────┐        ┌──────────────┐
    │  Web Server  │───────►│   API Layer  │
    └──────────────┘        └──────┬───────┘
                                   │
                    ┌──────────────┼──────────────┐
                    │              │              │
            ┌───────▼──────┐ ┌─────▼──────┐ ┌─────▼──────┐
            │  Business    │ │   Data     │ │  External  │
            │   Logic      │ │  Access    │ │   Service  │
            └──────────────┘ └────────────┘ └────────────┘
"""


class WebServer:
    """Компонент: Веб-сервер"""
    
    def __init__(self):
        self.api_layer = APILayer()
    
    def handle_request(self, request: str):
        """Обрабатывает HTTP запрос"""
        print(f"WebServer: Обработка запроса: {request}")
        return self.api_layer.process(request)


class APILayer:
    """Компонент: API слой"""
    
    def __init__(self):
        self.business_logic = BusinessLogic()
        self.data_access = DataAccess()
        self.external_service = ExternalService()
    
    def process(self, request: str):
        """Обрабатывает запрос через бизнес-логику"""
        print("APILayer: Маршрутизация запроса")
        result = self.business_logic.execute(request)
        data = self.data_access.save(result)
        self.external_service.notify(data)
        return data


class BusinessLogic:
    """Компонент: Бизнес-логика"""
    
    def execute(self, request: str):
        """Выполняет бизнес-логику"""
        print("BusinessLogic: Выполнение бизнес-логики")
        return f"Результат обработки: {request}"


class DataAccess:
    """Компонент: Доступ к данным"""
    
    def save(self, data: str):
        """Сохраняет данные"""
        print(f"DataAccess: Сохранение данных: {data}")
        return data


class ExternalService:
    """Компонент: Внешний сервис"""
    
    def notify(self, data: str):
        """Отправляет уведомление"""
        print(f"ExternalService: Уведомление отправлено: {data}")


def example_component_diagram():
    """Демонстрация диаграммы компонентов"""
    print("\n" + "=" * 70)
    print("ДИАГРАММА КОМПОНЕНТОВ")
    print("=" * 70)
    
    server = WebServer()
    server.handle_request("GET /api/users")


# ============================================================================
# 7. ОТНОШЕНИЯ В UML
# ============================================================================

"""
Типы отношений в UML:

1. Наследование (Inheritance/Generalization):
   ────────► (сплошная линия с треугольной стрелкой)
   Класс-потомок наследует от класса-родителя

2. Реализация (Realization):
   ─ ─ ─ ─ ─► (пунктирная линия с треугольной стрелкой)
   Класс реализует интерфейс

3. Ассоциация (Association):
   ────────► (сплошная линия со стрелкой)
   Классы связаны, могут существовать независимо

4. Агрегация (Aggregation):
   ────────► (сплошная линия с пустым ромбом)
   "Часть-целое", часть может существовать отдельно

5. Композиция (Composition):
   ────────► (сплошная линия с заполненным ромбом)
   "Часть-целое", часть не может существовать отдельно

6. Зависимость (Dependency):
   ─ ─ ─ ─ ─► (пунктирная линия со стрелкой)
   Один класс использует другой временно
"""


# Пример всех типов отношений
class Animal(ABC):
    """Базовый класс для наследования"""
    pass


class Dog(Animal):
    """Наследование: Dog наследует от Animal"""
    pass


class Flyable(ABC):
    """Интерфейс для реализации"""
    
    @abstractmethod
    def fly(self):
        pass


class Bird(Animal, Flyable):
    """Реализация: Bird реализует интерфейс Flyable"""
    
    def fly(self):
        return "Птица летит"


class Owner:
    """Владелец - для демонстрации ассоциации"""
    def __init__(self):
        self.pets: List[Animal] = []  # Ассоциация


class House:
    """Дом - для демонстрации композиции"""
    def __init__(self):
        self.rooms: List[Room] = []  # Композиция: комнаты не существуют без дома


class Room:
    """Комната - часть дома (композиция)"""
    pass


class School:
    """Школа - для демонстрации агрегации"""
    def __init__(self):
        self.students: List[Student] = []  # Агрегация: студенты существуют отдельно


class Student:
    """Студент - может существовать без школы (агрегация)"""
    pass


class Report:
    """Отчет - для демонстрации зависимости"""
    
    @staticmethod
    def generate(student: Student):
        """Зависимость: Report использует Student временно"""
        return f"Отчет для {student}"


# ============================================================================
# ГЛАВНАЯ ФУНКЦИЯ
# ============================================================================

if __name__ == "__main__":
    """
    Демонстрация основных концепций UML с примерами кода.
    """
    print("\n" + "=" * 70)
    print("UML (Unified Modeling Language) - Руководство с примерами")
    print("=" * 70)
    
    print("\n1. ДИАГРАММА КЛАССОВ")
    print("-" * 70)
    person = Person("Иван", 30)
    print(f"Person: {person.get_info()}")
    
    employee = Employee("Петр", 25, 50000)
    print(f"Employee: {employee.get_info()}, работает: {employee.work()}")
    
    dept = Department("IT")
    dept.add_employee(employee)
    print(f"Отдел {dept.name} имеет {len(dept.get_employees())} сотрудников")
    
    car = Car("Toyota")
    print(f"Автомобиль: {car.start()}")
    
    report = ReportGenerator.generate_report(employee)
    print(f"Отчет: {report}")
    
    circle = Circle(5)
    print(f"Рисование: {circle.draw()}")
    
    # Демонстрация других диаграмм
    example_sequence_diagram()
    example_state_diagram()
    example_activity_diagram()
    example_use_case_diagram()
    example_component_diagram()
    
    print("\n" + "=" * 70)
    print("РЕЗЮМЕ ТИПОВ ДИАГРАММ UML:")
    print("=" * 70)
    print("""
    1. Диаграмма классов - структура системы, классы и отношения
    2. Диаграмма последовательности - взаимодействие объектов во времени
    3. Диаграмма состояний - жизненный цикл объекта
    4. Диаграмма активности - поток операций (workflow)
    5. Диаграмма вариантов использования - взаимодействие актеров с системой
    6. Диаграмма компонентов - физическая структура системы
    
    ОТНОШЕНИЯ В UML:
    - Наследование: ────────► (сплошная линия с треугольной стрелкой)
    - Реализация: ─ ─ ─ ─ ─► (пунктирная линия с треугольной стрелкой)
    - Ассоциация: ────────► (сплошная линия со стрелкой)
    - Агрегация: ────────► (сплошная линия с пустым ромбом)
    - Композиция: ────────► (сплошная линия с заполненным ромбом)
    - Зависимость: ─ ─ ─ ─ ─► (пунктирная линия со стрелкой)
    """)
    print("=" * 70)
