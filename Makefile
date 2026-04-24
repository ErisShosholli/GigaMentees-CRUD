.PHONY: up down seed test

up:
	docker compose up -d

down:
	docker compose down

seed:
	docker exec -i giga_mentees_db psql -U giga -d giga_mentees < sql/seed.sql

test:
	python app.py mentee list
