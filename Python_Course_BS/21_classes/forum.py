# Класс User — модель пользователя форума
class User:
    # Конструктор: вызывается при создании объекта User(...)
    def __init__(self, username: str, email: str):
        # Сохраняем имя пользователя в атрибут экземпляра
        self.username = username
        # Сохраняем email пользователя в атрибут экземпляра
        self.email = email


# Класс Post — модель поста (сообщения) на форуме
class Post:
    # Конструктор: вызывается при создании объекта Post(...)
    def __init__(self, title: str, content: str, author: User):
        # Заголовок поста
        self.title = title
        # Текст (содержимое) поста
        self.content = content
        # Автор поста — объект класса User (ссылка на пользователя)
        self.author = author


# Класс Forum — «контейнер» форума: хранит пользователей и посты
class Forum:
    # Конструктор: создаёт пустой форум
    def __init__(self):
        # Список зарегистрированных пользователей
        self.users = []
        # Список всех постов на форуме
        self.posts = []

    # Регистрация нового пользователя
    def register_user(self, username: str, email: str):
        # Создаём объект User с переданными данными
        user = User(username, email)
        # Добавляем пользователя в список users форума
        self.users.append(user)
        # Возвращаем созданного пользователя (чтобы можно было использовать дальше)
        return user

    # Создание нового поста
    def create_post(self, title: str, content: str, author: User):
        # Создаём объект Post; author — уже существующий User
        post = Post(title, content, author)
        # Добавляем пост в список posts форума
        self.posts.append(post)
        # Возвращаем созданный пост
        return post

    # Возвращает список всех постов форума
    #def get_all_posts(self):
    #    return self.posts

    # Поиск пользователя по имени пользователя (username)
    def find_user_by_username(self, username: str):
        # Перебираем всех пользователей, зарегистрированных на форуме
        for user in self.users:
            # Если имя пользователя совпадает с искомым
            if user.username == username:
                # Возвращаем найденного пользователя
                return user
        # Если пользователь не найден — возвращаем None
        return None

    # Поиск пользователя по email
    def find_user_by_email(self, email: str):
        # Перебираем всех пользователей, зарегистрированных на форуме
        for user in self.users:
            # Если email пользователя совпадает с искомым
            if user.email == email:
                # Возвращаем найденного пользователя
                return user
        # Если пользователь не найден — возвращаем None
        return None

    # Поиск поста по его заголовку (title)
    def find_post_by_title(self, title: str):
        # Перебираем все посты форума
        for post in self.posts:
            # Если заголовок поста совпадает с искомым
            if post.title == title:
                # Возвращаем найденный пост
                return post
        # Если пост не найден — возвращаем None
        return None

    # Поиск всех постов конкретного автора
    def find_post_by_author(self, author: User):
        # Список для накопления найденных постов
        found_posts = []
        # Перебираем все посты форума
        for post in self.posts:
            # Если автор поста совпадает с искомым автором
            if post.author == author:
                found_posts.append(post)
        # Возвращаем список найденных постов
        return found_posts


# --- Демонстрация работы форума ---

# Создаём экземпляр форума
forum = Forum()
print("1--------------------------------")
# Регистрируем первого пользователя и сохраняем ссылку в переменную John
John = forum.register_user("John", "john@example.com")
# Регистрируем второго пользователя и сохраняем ссылку в переменную Jane
Jane = forum.register_user("Jane", "jane@example.com")
print(forum.users)


# John публикует первый пост (author=John — объект User)
forum.create_post("title: It my first post.", "content: This is a test post.", John)
# Jane публикует второй пост сразу после первого (индекс 1 в списке posts)
forum.create_post("title: It my second post.", "content: This is a test post.", Jane)
forum.create_post("title: It my third post.", "content: This is a test post.", John)
forum.create_post("title: It my fourth post.", "content: This is a test post.", John)
forum.create_post("title: It my fifth post.", "content: This is a test post.", John)
forum.create_post("title: It my sixth post.", "content: This is a test post.", John)
forum.create_post("title: It my seventh post.", "content: This is a test post.", John)
forum.create_post("title: It my eighth post.", "content: This is a test post.", John)
forum.create_post("title: It my ninth post.", "content: This is a test post.", John)
forum.create_post("title: It my tenth post.", "content: This is a test post.", John)
forum.create_post("title: It my third post.", "content: This is a test post.", Jane)
forum.create_post("title: It my fourth post.", "content: This is a test post.", Jane)
forum.create_post("title: It my fifth post.", "content: This is a test post.", Jane)
forum.create_post("title: It my sixth post.", "content: This is a test post.", Jane)
forum.create_post("title: It my seventh post.", "content: This is a test post.", Jane)
forum.create_post("title: It my eighth post.", "content: This is a test post.", Jane)
forum.create_post("title: It my ninth post.", "content: This is a test post.", Jane)
forum.create_post("title: It my tenth post.", "content: This is a test post.", Jane)
print("2--------------------------------")

# Выводим данные первого поста (индекс 0 — пост John)
print(forum.posts[0].title)
print(forum.posts[0].content)
# Через author обращаемся к объекту User — выводим имя и email автора
print(forum.posts[0].author.username)
print(forum.posts[0].author.email)
print("3--------------------------------")

# Получаем пользователей разными способами поиска
user_john = forum.find_user_by_username("John")
user_jane = forum.find_user_by_username("Jane")
user_john_email = forum.find_user_by_email("john@example.com")
user_jane_email = forum.find_user_by_email("jane@example.com")
print("4--------------------------------")
# Выводим имена найденных пользователей
print(user_john.username)
print(user_jane.username)
print(user_john_email.username)
print(user_jane_email.username)
print("5--------------------------------")
# Получаем посты по заголовку (строка должна совпадать с title при create_post)
post1 = forum.find_post_by_title("title: It my first post.")
post2 = forum.find_post_by_title("title: It my second post.")

# Выводим заголовки найденных постов
print(post1.title)
print(post2.title)
print("6--------------------------------")

# Детали второго поста по индексу (индекс 1 — пост Jane)
print(forum.posts[1].title)
print(forum.posts[1].content)
print(forum.posts[1].author.username)
print(forum.posts[1].author.email)
print("7--------------------------------")


# Те же данные второго поста через объект post2 (результат поиска по заголовку)
print(post2.title)
print(post2.content)
print(post2.author.username)
print(post2.author.email)

# Разделитель блока 8 — конец вывода post2, начало краткого повтора
print("8--------------------------------")

# Краткий повторный вывод для наглядности
print(user_john.username)
print(user_jane.username)
print(post1.title)
print("9--------------------------------")
print("These are the posts of John: \n")
# Выводим заголовки всех постов John по одному
found_posts = forum.find_post_by_author(John)
for post in found_posts:
    print(post.title)

# Выводим заголовки всех постов Jane по одному
found_posts = forum.find_post_by_author(Jane)
for post in found_posts:
    print(post.title)

print("10--------------------------------")

# Список заголовков постов John (list comprehension — сокращённый цикл)
print("these are the posts of John: \n")
found_posts = forum.find_post_by_author(John)
# Собираем только заголовки в новый список
found_posts_titles = [post.title for post in found_posts]
print(found_posts_titles)

print("11--------------------------------")

# Список заголовков постов Jane (list comprehension)
print("these are the posts of Jane: \n")
found_posts = forum.find_post_by_author(Jane)
found_posts_titles = [post.title for post in found_posts]
print(found_posts_titles)

print("12--------------------------------")

# Поиск постов по email автора: John
user_email = "john@example.com"
found_user = forum.find_user_by_email(user_email)
if found_user:
    # Если пользователь найден — получаем его посты и выводим заголовки
    posts_by_email = forum.find_post_by_author(found_user)
    print([post.title for post in posts_by_email])
else:
    # Если пользователь не найден — выводим сообщение об ошибке
    print("User with email john@example.com not found")

print("13--------------------------------")

# Поиск постов по email автора: Jane
user_email = "jane@example.com"
found_user = forum.find_user_by_email(user_email)
if found_user:
    posts_by_email = forum.find_post_by_author(found_user)
    print([post.title for post in posts_by_email])
else:
    print("User with email jane@example.com not found")
