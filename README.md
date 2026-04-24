# GigaAcademy Mentees CRUD

Week 5 homework — a Python CLI that manages GigaAcademy mentees and assessment scores, backed by PostgreSQL running in Docker.

**Level completed: Level 1 + Level 2**

## Prerequisites

- Docker Desktop — `docker --version`
- Python 3.11+ — `python --version`

## Setup

```bash
# 1. Copy env file
cp .env.example .env

# 2. Start the database (wipe volume first if upgrading from Level 1)
docker compose down -v
docker compose up -d

# 3. Create virtual env and install dependencies
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# 4. Seed the database
docker exec -i giga_mentees_db psql -U giga -d giga_mentees < sql/seed.sql
# Windows PowerShell:
Get-Content sql/seed.sql | docker exec -i giga_mentees_db psql -U giga -d giga_mentees
```

> If port 5433 is already in use, change `DB_PORT` in your `.env` (e.g. to `5434`).

## How to run

### Mentee commands

```bash
python app.py mentee add --name "Edison Alushaj" --email edison@example.com --cohort B5
python app.py mentee list
python app.py mentee update 1 --cohort B6
python app.py mentee delete 1
```
<<<<<<< HEAD
=======

### Report commands

```bash
python app.py report averages
python app.py report below --threshold 85
python app.py report assessments
```

### Record an assessment with scores

```bash
python app.py assessment record \
    --title "Month 1 Live Assessment" \
    --max 100 \
    --date 2026-04-10 \
    --scores blend@example.com:88 dren@example.com:71 alketa@example.com:95
```

## Make commands

```bash
make up      # start the database container
make down    # stop the container (keeps data)
make seed    # load seed data
make test    # smoke test: list all mentees
```

## Project structure

```
app.py        entry point
cli.py        argparse CLI — subcommands for mentee / report / assessment
queries.py    all SQL functions (CRUD + reports + transaction)
db.py         database connection helper
sql/
  schema.sql  table definitions (mentees, assessments, assessment_scores)
  seed.sql    test data
```

## What was hard

For me it was harder in the beginning to understand what the starter project contains also what is needed to be implemented, to create a clear plan on how to implement the logic.
>>>>>>> 9f28560 (finished level 2 of the assigment)
