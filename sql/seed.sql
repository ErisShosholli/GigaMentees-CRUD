-- Seed data for local testing.
-- Run: docker exec -i giga_mentees_db psql -U giga -d giga_mentees < sql/seed.sql

INSERT INTO mentees (full_name, email, cohort) VALUES
    ('Blend Sejdiu',     'blend@example.com',    'B5'),
    ('Dren Xhyliqi',     'dren@example.com',     'B5'),
    ('Alketa Shala',     'alketa@example.com',   'B5'),
    ('Lis Spahija',      'lis@example.com',       'B5'),
    ('Vigan Pireva',     'vigan@example.com',     'B5'),
    ('Alma Sadrija',     'alma@example.com',      'B5'),
    ('Ereza Greicevci',  'ereza@example.com',     'B5'),
    ('Fjolla Lushta',    'fjolla@example.com',    'B5'),
    ('Vese Emini',       'vese@example.com',      'B5')
ON CONFLICT (email) DO NOTHING;

INSERT INTO assessments (title, max_score, held_on) VALUES
    ('Week 1 Quiz',              100, '2026-04-03'),
    ('Month 1 Live Assessment',  100, '2026-04-10')
ON CONFLICT DO NOTHING;

INSERT INTO assessment_scores (mentee_id, assessment_id, score)
SELECT m.id, a.id, v.score
FROM (VALUES
    ('blend@example.com',   'Week 1 Quiz',             82),
    ('dren@example.com',    'Week 1 Quiz',             75),
    ('alketa@example.com',  'Week 1 Quiz',             91),
    ('alma@example.com',    'Week 1 Quiz',             88),
    ('vese@example.com',    'Week 1 Quiz',             79),
    ('blend@example.com',   'Month 1 Live Assessment', 88),
    ('dren@example.com',    'Month 1 Live Assessment', 71),
    ('alketa@example.com',  'Month 1 Live Assessment', 95),
    ('alma@example.com',    'Month 1 Live Assessment', 83),
    ('vese@example.com',    'Month 1 Live Assessment', 90)
) AS v(email, title, score)
JOIN mentees m ON m.email = v.email
JOIN assessments a ON a.title = v.title
ON CONFLICT DO NOTHING;
