# Система управления складами и товарами

REST API для управления продуктами и складами на Django Rest Framework.

## Установка

1. Клонировать репозиторий
2. Создать виртуальное окружение:
```bash
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
```

3. Установить зависимости:
```bash
   pip install -r requirements.txt
```

4. Создать базу данных PostgreSQL:
```sql
   CREATE DATABASE stocks_db;
```

5. Применить миграции:
```bash
   python manage.py migrate
```

6. Создать суперпользователя (опционально):
```bash
   python manage.py createsuperuser
```

7. Запустить сервер:
```bash
   python manage.py runserver
```

## API Endpoints

- `GET /api/v1/products/` - список продуктов
- `POST /api/v1/products/` - создать продукт
- `GET /api/v1/products/{id}/` - получить продукт
- `PUT/PATCH /api/v1/products/{id}/` - обновить продукт
- `DELETE /api/v1/products/{id}/` - удалить продукт
- `GET /api/v1/stocks/` - список складов
- `POST /api/v1/stocks/` - создать склад
- `GET /api/v1/stocks/{id}/` - получить склад
- `PUT/PATCH /api/v1/stocks/{id}/` - обновить склад
- `DELETE /api/v1/stocks/{id}/` - удалить склад

## Функции

- CRUD операции для продуктов и складов
- Поиск продуктов по названию и описанию
- Поиск складов по ID продукта
- Поиск складов по названию продукта
- Пагинация результатов