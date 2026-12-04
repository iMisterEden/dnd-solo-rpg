# Chronicles of the Abyss — D&D Solo RPG MVP

Minimal dark-fantasy web chat MVP for solo Dungeons & Dragons powered by FastAPI, async SQLAlchemy + PostgreSQL, Nginx, and Polza.ai (`z-ai/glm-5.3-flash`).

## Quick Start

1. Copy the environment template and set your Polza.ai API key in `.env`:

   ```bash
   cp .env.example .env
   ```

2. Build and start the stack:

   ```bash
   docker-compose up -d --build
   ```

3. Open `http://localhost` in your browser.
