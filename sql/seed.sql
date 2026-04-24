-- Optional seed data for local testing.
-- Run manually: docker exec -i giga_mentees_db psql -U giga -d giga_mentees < sql/seed.sql

INSERT INTO mentees (full_name, email, cohort) VALUES
    ('Eris Shosholli',     'eris@example.com',    'B5'),
    ('Edison Alushaj',     'dren@example.com',     'B5'),
    ('Arion Marekaj',     'arion@example.com',   'B5'),
    ('Ubejd Morina',      'ubejd@example.com',      'B5'),
    ('Yll Veliu',     'yll@example.com',    'B5'),
    ('Alma Sadrija',     'alma@example.com',     'B5'),
    ('Ereza Greicevci',  'ereza@example.com',    'B5'),
    ('Fjolla Lushta',    'fjolla@example.com',   'B5'),
    ('Vese Emini',       'vese@example.com',     'B5')
ON CONFLICT (email) DO NOTHING;
