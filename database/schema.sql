CREATE TABLE students (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    degree VARCHAR(100),
    gpa NUMERIC,
    skills JSONB
);

CREATE TABLE internships (
    id SERIAL PRIMARY KEY,
    company VARCHAR(100),
    title VARCHAR(100),
    description TEXT,
    required_skills JSONB
);

CREATE TABLE matches (
    id SERIAL PRIMARY KEY,
    student_id INT REFERENCES students(id),
    internship_id INT REFERENCES internships(id),
    score NUMERIC,
    explanation TEXT
);
