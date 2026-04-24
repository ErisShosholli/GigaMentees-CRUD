# GigaAcademy Mentees CRUD — Starter Repo

Week 5 homework. Build a Python CLI that manages GigaAcademy mentees in a PostgreSQL database running in Docker.

Read the full brief your mentor shared before starting.

## Prerequisites

- Docker Desktop (or Docker Engine) — `docker --version`
- Python 3.11 or newer — `python3 --version`

## Setup

```bash
# 1. Copy env file
cp .env.example .env

# 2. Start the database
docker compose up -d

# 3. Confirm it's running
docker ps

# 4. Create virtual env and install deps
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 5. Seed the DB (optional, once container is healthy)
docker exec -i giga_mentees_db psql -U giga -d giga_mentees < sql/seed.sql

# 6. Run the app
python app.py
```

## Stopping / tearing down

```bash
docker compose down           # stop the container, keep data
docker compose down -v        # also wipe the data volume (fresh start)
```
