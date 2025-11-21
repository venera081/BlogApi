Blog API — Test Task (Python/Django + DRF)Простой REST API для блога.
1. Возможности blog_api:

Посты
Создание постов (только авторизованные)
Просмотр списка постов (с пагинацией)
Гости могут видеть (только опубликованные (is_published=True)) посты
Просмотр одного поста
Изменение и удаление поста (только его автором)

Комментарии
Добавление комментариев к посту (только авторизованные)
Получение списка комментариев к конкретному посту
Поле is_approved (для модерации)

АвторизацияИспользуется TokenAuthentication (DRF Token Auth).

ДокументацияПодключён Swagger — автоматическая документация.


2. Стек технологий


Python 3
Django
Django REST Framework
DRF Token Authentication
Swagger
PostgreSQL (или SQLite по умолчанию)


3. Установка и запуск

1. Клонировать проектundefined
git clone https://github.com/venera081/blog_api.git
cd blog_api

### 2. Создать виртуальное окружение
python3 -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

### 3. Установить зависимости
pip install -r requirements.txt

### 4. Настроить переменные окружения
Создать файл .env:
SECRET_KEY=your_secret_key
DEBUG=True
DATABASE_URL=postgres://user:password@localhost:5432/dbname   # если используете PostgreSQL

### 5. Применить миграции
python manage.py migrate

### 6. Запустить сервер
python manage.py runserver


*4*. Авторизация
#Регистрация:
POST /api/v1/auth/registrat/
#Авторизация:
POST /api/v1/auth/authentication/

Ответ
{
  "token": "your_token_here"
}

Передача токена(в Headers):
Authorization: Token your_token_here


*5*. Основные эндпоинты
Посты:
| Метод  | URL                 | Описание                             |
| ------ | ------------------- | ------------------------------------ |
| GET    | /api/v1/posts/      | Список постов (пагинация)            |
| POST   | /api/v1/posts/      | Создать пост (только авторизованные) |
| GET    | /api/v1/posts/{id}/ | Детали поста                         |
| PUT    | /api/v1/posts/{id}/ | Обновить пост (только автор)         |
| DELETE | /api/v1/posts/{id}/ | Удалить пост (только автор)          |
Комментарии:
| Метод | URL                          | Описание             |
| ----- | ---------------------------- | -------------------- |
| GET   | /api/v1/posts/{id}/comments/ | Комментарии поста    |
| POST  | /api/v1/posts/{id}/comments/ | Добавить комментарий |


*6*. Документация
Swagger:
/swagger/
ReDoc:
/redoc/