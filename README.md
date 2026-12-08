# Хроники Бездны — Соло D&D 5e

Веб-приложение для сольной кампании D&D 5e в тёмном фэнтези на базе FastAPI, async SQLAlchemy + Alembic, PostgreSQL, Nginx, SSE и Polza.ai (`z-ai/glm-5.3-flash`).

Поток игрока: **Вход / Регистрация → Выбор персонажа → Создание персонажа (с шаблонами) → Персистентный игровой чат с листом героя**.

## Быстрый старт

1. Скопируйте `.env.example` в `.env` и заполните `POLZA_API_KEY` и `JWT_SECRET_KEY`:

   ```bash
   cp .env.example .env
   ```

2. Соберите и запустите стек (миграции `alembic upgrade head` выполняются автоматически при старте `backend`):

   ```bash
   docker compose down -v && docker compose up -d --build
   ```

3. Откройте `http://localhost` в браузере.

## Миграции базы данных (Alembic)

```bash
# Создать новую миграцию после изменения моделей:
docker compose exec backend alembic revision --autogenerate -m "describe change"

# Применить миграции вручную:
docker compose exec backend alembic upgrade head
```
