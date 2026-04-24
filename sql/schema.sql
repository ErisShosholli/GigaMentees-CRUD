-- GigaAcademy Mentees Tracker — schema
-- Auto-loaded by the Postgres container on first boot.

CREATE TABLE IF NOT EXISTS mentees (
    id          SERIAL PRIMARY KEY,
    full_name   VARCHAR(100) NOT NULL,
    email       VARCHAR(100) UNIQUE NOT NULL,
    cohort      VARCHAR(20)  NOT NULL,
    enrolled_on DATE         DEFAULT CURRENT_DATE
);

CREATE TABLE IF NOT EXISTS assessments (
    id        SERIAL PRIMARY KEY,
    title     VARCHAR(120) NOT NULL,
    max_score INT          NOT NULL CHECK (max_score > 0),
    held_on   DATE         NOT NULL
);

CREATE TABLE IF NOT EXISTS assessment_scores (
    mentee_id     INT NOT NULL REFERENCES mentees(id)     ON DELETE CASCADE,
    assessment_id INT NOT NULL REFERENCES assessments(id) ON DELETE CASCADE,
    score         INT NOT NULL CHECK (score >= 0),
    PRIMARY KEY (mentee_id, assessment_id)
);
