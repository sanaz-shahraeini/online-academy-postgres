# reports.py
import psycopg
from psycopg.rows import dict_row
from db import DATABASE_URL

def top_courses_by_enrollment(limit: int = 5):
    sql = """
    SELECT c.id, c.title, COUNT(e.student_id) AS enroll_count
    FROM courses c
    LEFT JOIN enrollments e ON e.course_id = c.id
    GROUP BY c.id
    ORDER BY enroll_count DESC, c.title ASC
    LIMIT %s;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql, (limit,))
        return cur.fetchall()

def avg_grade_per_course():
    sql = """
    SELECT c.id, c.title,
           ROUND(AVG(e.grade)::numeric, 2) AS avg_grade,
           COUNT(e.student_id) AS graded_count
    FROM courses c
    LEFT JOIN enrollments e ON e.course_id = c.id AND e.grade IS NOT NULL
    GROUP BY c.id
    ORDER BY avg_grade DESC NULLS LAST, c.title;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql)
        return cur.fetchall()

def academy_revenue():
    sql = """
    SELECT COALESCE(SUM(c.price), 0) AS total_revenue
    FROM enrollments e
    JOIN courses c ON c.id = e.course_id;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql)
        row = cur.fetchone()
        return row["total_revenue"] if row else 0

def active_students(limit: int = 5):
    sql = """
    SELECT s.id, (s.first_name || ' ' || s.last_name) AS full_name, COUNT(e.course_id) AS course_count
    FROM students s
    LEFT JOIN enrollments e ON e.student_id = s.id
    GROUP BY s.id
    ORDER BY course_count DESC, (s.first_name || ' ' || s.last_name) ASC
    LIMIT %s;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql, (limit,))
        return cur.fetchall()

def best_selling_courses(limit: int = 5):
    sql = """
    SELECT c.id, c.title,
           COUNT(e.id) AS enroll_count,
           COALESCE(SUM(c.price), 0) AS revenue
    FROM courses c
    LEFT JOIN enrollments e ON e.course_id = c.id
    GROUP BY c.id
    ORDER BY revenue DESC, enroll_count DESC, c.title ASC
    LIMIT %s;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql, (limit,))
        return cur.fetchall()

def topic_trends(limit: int = 5):
    """
    Trend by department (dept): count enrollments per dept.
    """
    sql = """
    SELECT c.dept,
           COUNT(e.id) AS enroll_count
    FROM courses c
    LEFT JOIN enrollments e ON e.course_id = c.id
    GROUP BY c.dept
    ORDER BY enroll_count DESC, c.dept ASC
    LIMIT %s;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql, (limit,))
        return cur.fetchall()
