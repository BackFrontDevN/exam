# Transactions REST API

Простой Django DRF сервис для работы с транзакциями.

## Эндпоинты

- `POST /transactions/` — загрузка транзакции
- `DELETE /transactions/` — удаление всех транзакций
- `GET /statistics/` — получение статистики по транзакциям
- `GET /swagger/` — Swagger API документация

## Локальный запуск

1. Создайте виртуальное окружение:
   ```bash
   python -m venv venv
   .\venv\Scripts\activate
   ```
2. Установите зависимости:
   ```bash
   pip install -r requirements.txt
   ```
3. Убедитесь, что PostgreSQL доступен на `localhost:5432`.
4. Выполните миграции:
   ```bash
   python manage.py migrate
   ```
5. Запустите сервер:
   ```bash
   python manage.py runserver
   ```
6. Откройте документацию: `http://127.0.0.1:8000/swagger/`

> В Docker Compose `POSTGRES_HOST` переопределяется в `db`, поэтому при запуске через `docker compose up --build` будет использоваться контейнер PostgreSQL.

## Запуск через Docker Compose

```bash
docker compose up --build
```

Swagger будет доступен по адресу `http://localhost:8000/swagger/`.
