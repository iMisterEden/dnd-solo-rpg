# Chronicles of the Abyss — D&D Solo RPG

Dark-fantasy web chat for solo Dungeons & Dragons powered by FastAPI, async SQLAlchemy + Alembic, PostgreSQL, Nginx, Server-Sent Events (SSE), and Polza.ai (`z-ai/glm-5.3-flash`).

## Quick Start

1. Copy the environment template and set your Polza.ai API key in `.env`:

   ```bash
   cp .env.example .env
   ```

2. Build and start the stack (the backend container runs `alembic upgrade head` on startup):

   ```bash
   docker-compose up -d --build
   ```

3. Open `http://localhost` in your browser.

## Database Migrations (Alembic)

Create a new migration after editing ORM models:

```bash
docker-compose exec backend alembic revision --autogenerate -m "describe change"
```

Apply pending migrations manually:

```bash
docker-compose exec backend alembic upgrade head
```
