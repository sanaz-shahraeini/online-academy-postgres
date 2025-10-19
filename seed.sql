-- seed.sql
INSERT INTO students (first_name, last_name, email)
VALUES ('Sara', 'Rahimi', 'sara@example.com'),
       ('Ali', 'Karimi', 'ali@example.com'),
       ('Neda', 'Asadi', 'neda@example.com')
ON CONFLICT DO NOTHING;

INSERT INTO courses (title, hours, price, dept)
VALUES ('Python Fundamentals', 40, 49, 'programming'),
       ('Databases 101', 30, 59, 'data'),
       ('AI for Everyone', 20, 199, 'ai')
ON CONFLICT DO NOTHING;

-- Sample enrollments (grade is NOT NULL in schema)
INSERT INTO enrollments (student_id, course_id, grade, feedback)
SELECT s.id, c.id, 18, 'Great intro to Python'
FROM students s, courses c
WHERE s.email = 'sara@example.com' AND c.title = 'Python Fundamentals'
ON CONFLICT DO NOTHING;

INSERT INTO enrollments (student_id, course_id, grade, feedback)
SELECT s.id, c.id, 16, 'Useful content'
FROM students s, courses c
WHERE s.email = 'ali@example.com' AND c.title = 'Databases 101'
ON CONFLICT DO NOTHING;

INSERT INTO enrollments (student_id, course_id, grade, feedback)
SELECT s.id, c.id, 19, 'Excellent overview'
FROM students s, courses c
WHERE s.email = 'neda@example.com' AND c.title = 'AI for Everyone'
ON CONFLICT DO NOTHING;
