"""
ПРИНЦИПЫ SOLID - Фундаментальные принципы объектно-ориентированного программирования

SOLID - это акроним, обозначающий пять основных принципов объектно-ориентированного
программирования и проектирования, предложенных Робертом Мартином (Uncle Bob).

Принципы SOLID:
    S - Single Responsibility Principle (Принцип единственной ответственности)
    O - Open/Closed Principle (Принцип открытости/закрытости)
    L - Liskov Substitution Principle (Принцип подстановки Лисков)
    I - Interface Segregation Principle (Принцип разделения интерфейса)
    D - Dependency Inversion Principle (Принцип инверсии зависимостей)

Зачем нужны принципы SOLID:
    - Улучшают читаемость и поддерживаемость кода
    - Упрощают тестирование
    - Уменьшают связанность между компонентами
    - Повышают переиспользуемость кода
    - Делают код более гибким и расширяемым
"""

from abc import ABC, abstractmethod
from typing import List, Dict
from datetime import datetime


# ============================================================================
# S - SINGLE RESPONSIBILITY PRINCIPLE (Принцип единственной ответственности)
# ============================================================================

"""
Принцип единственной ответственности (SRP):
    Класс должен иметь только одну причину для изменения.
    Каждый класс должен отвечать только за одну задачу или функциональность.

Нарушение принципа:
    Класс, который делает слишком много вещей, становится сложным для понимания,
    тестирования и поддержки.
"""


# ❌ ПЛОХО: Нарушение SRP
class BadEmployee:
    """
    Этот класс нарушает SRP, потому что он отвечает за:
    1. Хранение данных сотрудника
    2. Вычисление зарплаты
    3. Сохранение в базу данных
    4. Отправку email
    
    Если изменится способ расчета зарплаты, способ сохранения или отправки email,
    придется изменять этот класс.
    """
    
    def __init__(self, name: str, position: str, salary: float):
        self.name = name
        self.position = position
        self.salary = salary
    
    def calculate_salary(self) -> float:
        """Вычисление зарплаты - это одна ответственность"""
        # Сложная логика расчета
        return self.salary * 1.1
    
    def save_to_database(self):
        """Сохранение в БД - это другая ответственность"""
        print(f"Сохранение {self.name} в базу данных...")
        # Логика сохранения
    
    def send_email(self, message: str):
        """Отправка email - это третья ответственность"""
        print(f"Отправка email {self.name}: {message}")
        # Логика отправки


# ✅ ХОРОШО: Соблюдение SRP
class Employee:
    """
    Класс Employee отвечает ТОЛЬКО за хранение данных сотрудника.
    Это его единственная ответственность.
    """
    
    def __init__(self, name: str, position: str, base_salary: float):
        self.name = name
        self.position = position
        self.base_salary = base_salary


class SalaryCalculator:
    """
    Класс SalaryCalculator отвечает ТОЛЬКО за расчет зарплаты.
    Если изменится логика расчета, изменяем только этот класс.
    """
    
    @staticmethod
    def calculate(employee: Employee) -> float:
        """Вычисляет зарплату сотрудника"""
        # Можно добавить сложную логику: бонусы, надбавки, налоги
        return employee.base_salary * 1.1


class EmployeeRepository:
    """
    Класс EmployeeRepository отвечает ТОЛЬКО за сохранение/загрузку данных.
    Если изменится способ хранения (БД, файл, API), изменяем только этот класс.
    """
    
    def save(self, employee: Employee):
        """Сохраняет сотрудника в хранилище"""
        print(f"Сохранение {employee.name} в базу данных...")
        # Логика сохранения
    
    def load(self, employee_id: int) -> Employee:
        """Загружает сотрудника из хранилища"""
        # Логика загрузки
        pass


class EmailService:
    """
    Класс EmailService отвечает ТОЛЬКО за отправку email.
    Если изменится способ отправки (SMTP, API, очередь), изменяем только этот класс.
    """
    
    @staticmethod
    def send(employee: Employee, message: str):
        """Отправляет email сотруднику"""
        print(f"Отправка email {employee.name}: {message}")
        # Логика отправки


# Пример использования с соблюдением SRP
def example_srp():
    """Демонстрация принципа единственной ответственности"""
    print("=" * 70)
    print("S - SINGLE RESPONSIBILITY PRINCIPLE")
    print("=" * 70)
    
    employee = Employee("Иван Иванов", "Разработчик", 100000)
    
    # Каждый класс отвечает за свою задачу
    salary = SalaryCalculator.calculate(employee)
    print(f"Зарплата {employee.name}: {salary}")
    
    repository = EmployeeRepository()
    repository.save(employee)
    
    EmailService.send(employee, "Добро пожаловать в компанию!")


# ============================================================================
# O - OPEN/CLOSED PRINCIPLE (Принцип открытости/закрытости)
# ============================================================================

"""
Принцип открытости/закрытости (OCP):
    Программные сущности должны быть открыты для расширения, но закрыты для модификации.
    
    Это означает:
    - Открыты для расширения: можно добавлять новую функциональность
    - Закрыты для модификации: не нужно изменять существующий код
"""


# ❌ ПЛОХО: Нарушение OCP
class BadAreaCalculator:
    """
    Этот класс нарушает OCP, потому что для добавления нового типа фигуры
    нужно изменять метод calculate_area(), добавляя новые if/elif.
    """
    
    @staticmethod
    def calculate_area(shape: Dict) -> float:
        """Вычисляет площадь фигуры"""
        if shape["type"] == "circle":
            return 3.14 * shape["radius"] ** 2
        elif shape["type"] == "rectangle":
            return shape["width"] * shape["height"]
        elif shape["type"] == "triangle":
            return 0.5 * shape["base"] * shape["height"]
        # Чтобы добавить новую фигуру, нужно изменить этот метод!
        else:
            raise ValueError("Неизвестный тип фигуры")


# ✅ ХОРОШО: Соблюдение OCP
class Shape(ABC):
    """
    Абстрактный базовый класс для всех фигур.
    Новые фигуры можно добавлять, создавая новые классы, НЕ изменяя существующий код.
    """
    
    @abstractmethod
    def area(self) -> float:
        """Вычисляет площадь фигуры"""
        pass


class Circle(Shape):
    """Круг - конкретная реализация фигуры"""
    
    def __init__(self, radius: float):
        self.radius = radius
    
    def area(self) -> float:
        """Вычисляет площадь круга"""
        return 3.14 * self.radius ** 2


class Rectangle(Shape):
    """Прямоугольник - конкретная реализация фигуры"""
    
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height
    
    def area(self) -> float:
        """Вычисляет площадь прямоугольника"""
        return self.width * self.height


class Triangle(Shape):
    """Треугольник - конкретная реализация фигуры"""
    
    def __init__(self, base: float, height: float):
        self.base = base
        self.height = height
    
    def area(self) -> float:
        """Вычисляет площадь треугольника"""
        return 0.5 * self.base * self.height


# Новую фигуру можно добавить БЕЗ изменения существующего кода!
class Square(Shape):
    """Квадрат - новая фигура, добавленная без изменения существующего кода"""
    
    def __init__(self, side: float):
        self.side = side
    
    def area(self) -> float:
        """Вычисляет площадь квадрата"""
        return self.side ** 2


class AreaCalculator:
    """
    Этот класс закрыт для модификации, но открыт для расширения.
    Можно добавлять новые фигуры, не изменяя этот класс.
    """
    
    @staticmethod
    def calculate_total_area(shapes: List[Shape]) -> float:
        """
        Вычисляет общую площадь всех фигур.
        Работает с любой фигурой, реализующей интерфейс Shape.
        """
        return sum(shape.area() for shape in shapes)


def example_ocp():
    """Демонстрация принципа открытости/закрытости"""
    print("\n" + "=" * 70)
    print("O - OPEN/CLOSED PRINCIPLE")
    print("=" * 70)
    
    shapes: List[Shape] = [
        Circle(5),
        Rectangle(4, 6),
        Triangle(3, 4),
        Square(5)  # Новая фигура добавлена без изменения существующего кода!
    ]
    
    total_area = AreaCalculator.calculate_total_area(shapes)
    print(f"Общая площадь всех фигур: {total_area:.2f}")


# ============================================================================
# L - LISKOV SUBSTITUTION PRINCIPLE (Принцип подстановки Лисков)
# ============================================================================

"""
Принцип подстановки Лисков (LSP):
    Объекты в программе должны быть заменяемы экземплярами их подтипов без изменения
    правильности выполнения программы.
    
    Проще говоря: подклассы должны быть взаимозаменяемы с их базовыми классами.
"""


# ❌ ПЛОХО: Нарушение LSP
class BadRectangle:
    """Прямоугольник"""
    
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height
    
    def set_width(self, width: float):
        self.width = width
    
    def set_height(self, height: float):
        self.height = height
    
    def area(self) -> float:
        return self.width * self.height


class BadSquare(BadRectangle):
    """
    Квадрат наследуется от прямоугольника, но нарушает LSP.
    Квадрат не может быть заменен прямоугольником, потому что изменение ширины
    также изменяет высоту, что неожиданно для кода, работающего с прямоугольником.
    """
    
    def __init__(self, side: float):
        super().__init__(side, side)
    
    def set_width(self, width: float):
        """Нарушение LSP: изменение ширины также изменяет высоту!"""
        self.width = width
        self.height = width  # Это неожиданное поведение!
    
    def set_height(self, height: float):
        """Нарушение LSP: изменение высоты также изменяет ширину!"""
        self.width = height
        self.height = height  # Это неожиданное поведение!


# ✅ ХОРОШО: Соблюдение LSP
class ShapeLSP(ABC):
    """Базовый класс для всех фигур"""
    
    @abstractmethod
    def area(self) -> float:
        """Вычисляет площадь фигуры"""
        pass


class RectangleLSP(ShapeLSP):
    """Прямоугольник - правильная реализация"""
    
    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height
    
    def area(self) -> float:
        return self.width * self.height


class SquareLSP(ShapeLSP):
    """
    Квадрат - правильная реализация.
    Квадрат НЕ наследуется от прямоугольника, а реализует тот же интерфейс ShapeLSP.
    Теперь SquareLSP и RectangleLSP взаимозаменяемы через интерфейс ShapeLSP.
    """
    
    def __init__(self, side: float):
        self.side = side
    
    def area(self) -> float:
        return self.side ** 2


def process_shapes(shapes: List[ShapeLSP]):
    """
    Эта функция работает с любыми фигурами, реализующими ShapeLSP.
    RectangleLSP и SquareLSP полностью взаимозаменяемы здесь.
    """
    for shape in shapes:
        print(f"Площадь фигуры: {shape.area():.2f}")


def example_lsp():
    """Демонстрация принципа подстановки Лисков"""
    print("\n" + "=" * 70)
    print("L - LISKOV SUBSTITUTION PRINCIPLE")
    print("=" * 70)
    
    shapes: List[ShapeLSP] = [
        RectangleLSP(4, 5),
        SquareLSP(5),
        RectangleLSP(3, 7)
    ]
    
    # Все фигуры взаимозаменяемы через интерфейс ShapeLSP
    process_shapes(shapes)


# ============================================================================
# I - INTERFACE SEGREGATION PRINCIPLE (Принцип разделения интерфейса)
# ============================================================================

"""
Принцип разделения интерфейса (ISP):
    Клиенты не должны зависеть от интерфейсов, которые они не используют.
    Лучше иметь много специфичных интерфейсов, чем один универсальный.

    Проще говоря: интерфейсы должны быть маленькими и специфичными.
"""


# ❌ ПЛОХО: Нарушение ISP
class BadWorker(ABC):
    """
    Этот интерфейс нарушает ISP, потому что заставляет классы реализовывать
    методы, которые им не нужны.
    """
    
    @abstractmethod
    def work(self):
        """Работать"""
        pass
    
    @abstractmethod
    def eat(self):
        """Есть"""
        pass
    
    @abstractmethod
    def sleep(self):
        """Спать"""
        pass


class BadHumanWorker(BadWorker):
    """Человек-работник - должен реализовать все методы"""
    
    def work(self):
        print("Человек работает")
    
    def eat(self):
        print("Человек ест")
    
    def sleep(self):
        print("Человек спит")


class BadRobotWorker(BadWorker):
    """
    Робот-работник - вынужден реализовывать методы eat() и sleep(),
    которые ему не нужны! Это нарушение ISP.
    """
    
    def work(self):
        print("Робот работает")
    
    def eat(self):
        """Робот не ест! Но вынужден реализовать этот метод"""
        raise NotImplementedError("Роботы не едят!")
    
    def sleep(self):
        """Робот не спит! Но вынужден реализовать этот метод"""
        raise NotImplementedError("Роботы не спят!")


# ✅ ХОРОШО: Соблюдение ISP
class Workable(ABC):
    """Интерфейс для работы - только то, что нужно для работы"""
    
    @abstractmethod
    def work(self):
        """Работать"""
        pass


class Eatable(ABC):
    """Интерфейс для еды - только то, что нужно для еды"""
    
    @abstractmethod
    def eat(self):
        """Есть"""
        pass


class Sleepable(ABC):
    """Интерфейс для сна - только то, что нужно для сна"""
    
    @abstractmethod
    def sleep(self):
        """Спать"""
        pass


class HumanWorker(Workable, Eatable, Sleepable):
    """
    Человек-работник реализует все три интерфейса,
    потому что человек может работать, есть и спать.
    """
    
    def work(self):
        print("Человек работает")
    
    def eat(self):
        print("Человек ест")
    
    def sleep(self):
        print("Человек спит")


class RobotWorker(Workable):
    """
    Робот-работник реализует ТОЛЬКО интерфейс Workable,
    потому что робот только работает, но не ест и не спит.
    Не нужно реализовывать ненужные методы!
    """
    
    def work(self):
        print("Робот работает")


def manage_workers(workers: List[Workable]):
    """
    Эта функция работает с любыми объектами, реализующими Workable.
    Не важно, человек это или робот - главное, что они могут работать.
    """
    for worker in workers:
        worker.work()


def example_isp():
    """Демонстрация принципа разделения интерфейса"""
    print("\n" + "=" * 70)
    print("I - INTERFACE SEGREGATION PRINCIPLE")
    print("=" * 70)
    
    workers: List[Workable] = [
        HumanWorker(),
        RobotWorker(),
        HumanWorker()
    ]
    
    # Все работники могут работать, независимо от того, человек это или робот
    manage_workers(workers)
    
    # Человек может также есть и спать
    human = HumanWorker()
    human.eat()
    human.sleep()


# ============================================================================
# D - DEPENDENCY INVERSION PRINCIPLE (Принцип инверсии зависимостей)
# ============================================================================

"""
Принцип инверсии зависимостей (DIP):
    Модули высокого уровня не должны зависеть от модулей низкого уровня.
    Оба должны зависеть от абстракций.
    
    Абстракции не должны зависеть от деталей. Детали должны зависеть от абстракций.

    Проще говоря: зависеть нужно от абстракций (интерфейсов), а не от конкретных реализаций.
"""


# ❌ ПЛОХО: Нарушение DIP
class BadMySQLDatabase:
    """Конкретная реализация MySQL базы данных"""
    
    def connect(self):
        print("Подключение к MySQL...")
    
    def query(self, sql: str):
        print(f"Выполнение MySQL запроса: {sql}")


class BadPostgreSQLDatabase:
    """Конкретная реализация PostgreSQL базы данных"""
    
    def connect(self):
        print("Подключение к PostgreSQL...")
    
    def query(self, sql: str):
        print(f"Выполнение PostgreSQL запроса: {sql}")


class BadUserService:
    """
    Этот класс нарушает DIP, потому что напрямую зависит от конкретной
    реализации базы данных (BadMySQLDatabase).
    
    Если нужно переключиться на PostgreSQL, придется изменять этот класс!
    """
    
    def __init__(self):
        # Прямая зависимость от конкретного класса!
        self.db = BadMySQLDatabase()
        self.db.connect()
    
    def get_user(self, user_id: int):
        """Получает пользователя из базы данных"""
        self.db.query(f"SELECT * FROM users WHERE id = {user_id}")


# ✅ ХОРОШО: Соблюдение DIP
class Database(ABC):
    """
    Абстракция (интерфейс) для работы с базой данных.
    Все конкретные реализации должны зависеть от этой абстракции.
    """
    
    @abstractmethod
    def connect(self):
        """Подключается к базе данных"""
        pass
    
    @abstractmethod
    def query(self, sql: str):
        """Выполняет SQL запрос"""
        pass


class MySQLDatabase(Database):
    """Конкретная реализация MySQL - зависит от абстракции Database"""
    
    def connect(self):
        print("Подключение к MySQL...")
    
    def query(self, sql: str):
        print(f"Выполнение MySQL запроса: {sql}")


class PostgreSQLDatabase(Database):
    """Конкретная реализация PostgreSQL - зависит от абстракции Database"""
    
    def connect(self):
        print("Подключение к PostgreSQL...")
    
    def query(self, sql: str):
        print(f"Выполнение PostgreSQL запроса: {sql}")


class UserService:
    """
    Этот класс соблюдает DIP, потому что зависит от абстракции Database,
    а не от конкретной реализации.
    
    Можно легко переключиться на любую БД, реализующую интерфейс Database,
    без изменения этого класса!
    """
    
    def __init__(self, database: Database):
        """
        Зависимость от абстракции, а не от конкретного класса.
        Конкретная реализация передается извне (Dependency Injection).
        """
        self.db = database
        self.db.connect()
    
    def get_user(self, user_id: int):
        """Получает пользователя из базы данных"""
        self.db.query(f"SELECT * FROM users WHERE id = {user_id}")


def example_dip():
    """Демонстрация принципа инверсии зависимостей"""
    print("\n" + "=" * 70)
    print("D - DEPENDENCY INVERSION PRINCIPLE")
    print("=" * 70)
    
    # Можно использовать MySQL
    mysql_db = MySQLDatabase()
    user_service_mysql = UserService(mysql_db)
    user_service_mysql.get_user(1)
    
    print()
    
    # Можно легко переключиться на PostgreSQL БЕЗ изменения UserService!
    postgres_db = PostgreSQLDatabase()
    user_service_postgres = UserService(postgres_db)
    user_service_postgres.get_user(1)


# ============================================================================
# ПРАКТИЧЕСКИЙ ПРИМЕР: Применение всех принципов SOLID
# ============================================================================

"""
Пример системы управления задачами, которая соблюдает все принципы SOLID.
"""


# S - Single Responsibility: Каждый класс отвечает за одну вещь
class Task:
    """Отвечает только за хранение данных задачи"""
    
    def __init__(self, id: int, title: str, description: str, status: str = "new"):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.created_at = datetime.now()


class TaskRepository(ABC):
    """Абстракция для хранения задач (DIP)"""
    
    @abstractmethod
    def save(self, task: Task):
        pass
    
    @abstractmethod
    def find_by_id(self, task_id: int) -> Task:
        pass
    
    @abstractmethod
    def find_all(self) -> List[Task]:
        pass


class InMemoryTaskRepository(TaskRepository):
    """Конкретная реализация хранилища в памяти"""
    
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
    
    def save(self, task: Task):
        self._tasks[task.id] = task
    
    def find_by_id(self, task_id: int) -> Task:
        return self._tasks.get(task_id)
    
    def find_all(self) -> List[Task]:
        return list(self._tasks.values())


class TaskStatusUpdater:
    """Отвечает только за обновление статуса задачи"""
    
    @staticmethod
    def update_status(task: Task, new_status: str):
        """Обновляет статус задачи"""
        task.status = new_status
        print(f"Статус задачи '{task.title}' изменен на '{new_status}'")


class TaskNotifier(ABC):
    """Абстракция для уведомлений (ISP, DIP)"""
    
    @abstractmethod
    def notify(self, task: Task, message: str):
        pass


class EmailNotifier(TaskNotifier):
    """Реализация уведомлений по email"""
    
    def notify(self, task: Task, message: str):
        print(f"Email: {message} для задачи '{task.title}'")


class SMSNotifier(TaskNotifier):
    """Реализация уведомлений по SMS"""
    
    def notify(self, task: Task, message: str):
        print(f"SMS: {message} для задачи '{task.title}'")


class TaskService:
    """
    Сервис для работы с задачами.
    Соблюдает все принципы SOLID:
    - SRP: отвечает только за бизнес-логику работы с задачами
    - OCP: открыт для расширения через новые репозитории и уведомители
    - LSP: работает с любой реализацией TaskRepository и TaskNotifier
    - ISP: зависит только от нужных интерфейсов
    - DIP: зависит от абстракций, а не от конкретных реализаций
    """
    
    def __init__(self, repository: TaskRepository, notifier: TaskNotifier):
        """
        Dependency Injection: зависимости передаются извне.
        Можно легко заменить реализацию без изменения этого класса.
        """
        self.repository = repository
        self.notifier = notifier
    
    def create_task(self, title: str, description: str) -> Task:
        """Создает новую задачу"""
        task_id = len(self.repository.find_all()) + 1
        task = Task(task_id, title, description)
        self.repository.save(task)
        self.notifier.notify(task, "Задача создана")
        return task
    
    def complete_task(self, task_id: int):
        """Завершает задачу"""
        task = self.repository.find_by_id(task_id)
        if task:
            TaskStatusUpdater.update_status(task, "completed")
            self.repository.save(task)
            self.notifier.notify(task, "Задача завершена")
        else:
            raise ValueError(f"Задача с id {task_id} не найдена")


def example_solid_complete():
    """Полный пример применения всех принципов SOLID"""
    print("\n" + "=" * 70)
    print("ПОЛНЫЙ ПРИМЕР: Применение всех принципов SOLID")
    print("=" * 70)
    
    # Создаем зависимости (можно легко заменить на другие реализации)
    repository = InMemoryTaskRepository()
    notifier = EmailNotifier()
    
    # Создаем сервис с внедренными зависимостями
    task_service = TaskService(repository, notifier)
    
    # Используем сервис
    task1 = task_service.create_task("Изучить SOLID", "Изучить принципы SOLID")
    task2 = task_service.create_task("Написать код", "Написать примеры кода")
    
    print()
    task_service.complete_task(task1.id)
    
    print("\nВсе задачи:")
    for task in repository.find_all():
        print(f"  - {task.title} ({task.status})")


# ============================================================================
# ГЛАВНАЯ ФУНКЦИЯ
# ============================================================================

if __name__ == "__main__":
    """
    Демонстрация всех принципов SOLID с примерами кода.
    """
    print("\n" + "=" * 70)
    print("ПРИНЦИПЫ SOLID - Примеры кода и объяснения")
    print("=" * 70)
    
    # Демонстрация каждого принципа
    example_srp()
    example_ocp()
    example_lsp()
    example_isp()
    example_dip()
    example_solid_complete()
    
    print("\n" + "=" * 70)
    print("РЕЗЮМЕ:")
    print("=" * 70)
    print("""
    S - Single Responsibility: Один класс = одна ответственность
    O - Open/Closed: Открыт для расширения, закрыт для модификации
    L - Liskov Substitution: Подклассы должны быть взаимозаменяемы с базовыми классами
    I - Interface Segregation: Много маленьких интерфейсов лучше одного большого
    D - Dependency Inversion: Зависеть от абстракций, а не от конкретных реализаций
    
    Соблюдение принципов SOLID делает код:
    - Более читаемым и понятным
    - Легче тестируемым
    - Более гибким и расширяемым
    - Менее связанным
    - Более переиспользуемым
    """)
    print("=" * 70)
