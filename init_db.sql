-- Create onlineAcademy Database
CREATE SCHEMA IF NOT EXISTS onlineAcademy;

CREATE TABLE IF NOT EXISTS students(
    id SERIAL PRIMARY KEY,
    first_name VARCHAR(50) NOT NULL,
    last_name VARCHAR(50) NOT NULL,
    email TEXT UNIQUE NOT NULL,
    phone VARCHAR(11)
);

CREATE TABLE IF NOT EXISTS courses(
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    hours INT NOT NULL,
    price INT NOT NULL CHECK(price>=0),
    dept VARCHAR(20) NOT NULL
);

CREATE TABLE IF NOT EXISTS enrollments(
     id SERIAL PRIMARY KEY,
     student_id INT REFERENCES students(id) ON DELETE CASCADE,
     course_id INT REFERENCES courses(id) ON DELETE CASCADE,
     grade INT NOT NULL,
     feedback TEXT,
     enrolled_at TIMESTAMP NOT NULL DEFAULT now(),
     UNIQUE(student_id, course_id)
);