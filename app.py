# app.py
import sys
from typing import Optional
import psycopg
from psycopg.rows import dict_row
from db import DATABASE_URL
import reports

def add_student(first_name: str, last_name: str, email: str):
    sql = """
    INSERT INTO students (first_name, last_name, email)
    VALUES (%s, %s, %s)
    ON CONFLICT (email) DO NOTHING
    RETURNING id;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql, (first_name, last_name, email))
        row = cur.fetchone()
        if row:
            print(f"✅ Student created with id={row['id']}")
        else:
            # ایمیل تکراری
            cur.execute("SELECT id FROM students WHERE email=%s;", (email,))
            sid = cur.fetchone()
            if sid:
                print(f"ℹ️ Student already exists with id={sid['id']}")
            else:
                print("ℹ️ Student already exists.")

def add_course(title: str, hours: int, price: float, dept: str):
    sql = """
    INSERT INTO courses (title, hours, price, dept)
    VALUES (%s, %s, %s, %s)
    RETURNING id;
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute(sql, (title, hours, price, dept))
        row = cur.fetchone()
        print(f"✅ Course created with id={row['id']}")

def enroll(student_email: str, course_title: str):
    """
    ثبت‌نام دانشجو در دوره:
    - یافتن id ها
    - جلوگیری از ثبت‌نام تکراری
    - انجام اتمیک در تراکنش
    """
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn:
        try:
            with conn.cursor() as cur, conn.transaction():
                # پیدا کردن student و course
                cur.execute("SELECT id FROM students WHERE email=%s;", (student_email,))
                st = cur.fetchone()
                if not st:
                    raise ValueError("Student not found")

                cur.execute("SELECT id FROM courses WHERE title=%s;", (course_title,))
                cr = cur.fetchone()
                if not cr:
                    raise ValueError("Course not found")

                student_id = st["id"]
                course_id = cr["id"]

                # جلوگیری از ثبت‌نام تکراری
                cur.execute("""
                    SELECT 1 FROM enrollments WHERE student_id=%s AND course_id=%s;
                """, (student_id, course_id))
                if cur.fetchone():
                    print("ℹ️ Already enrolled.")
                    return

                # ثبت‌نام
                cur.execute("""
                    INSERT INTO enrollments (student_id, course_id, grade)
                    VALUES (%s, %s, %s);
                """, (student_id, course_id, 0))

                print("✅ Enrolled successfully (transaction committed).")
        except Exception as e:
            # transaction rollbacks automatically on exception
            print(f"❌ Failed to enroll: {e}")

def grade(student_email: str, course_title: str, grade_value: int, feedback: Optional[str] = None):
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute("SELECT id FROM students WHERE email=%s;", (student_email,))
        st = cur.fetchone()
        if not st:
            print("❌ Student not found")
            return
        cur.execute("SELECT id FROM courses WHERE title=%s;", (course_title,))
        cr = cur.fetchone()
        if not cr:
            print("❌ Course not found")
            return
        cur.execute("""
            UPDATE enrollments
            SET grade=%s, feedback=%s
            WHERE student_id=%s AND course_id=%s
            RETURNING student_id;
        """, (grade_value, feedback, st["id"], cr["id"]))
        if cur.fetchone():
            print("✅ Grade/feedback saved.")
        else:
            print("❌ Enrollment not found.")

def list_students():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT id, first_name, last_name, email
            FROM students
            ORDER BY id;
        """)
        rows = cur.fetchall()
    for r in rows:
        full_name = f"{r['first_name']} {r['last_name']}"
        print(f"{r['id']:>3} | {full_name:<20} | {r['email']}")

def list_courses():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT id, title, hours, price, dept
            FROM courses
            ORDER BY id;
        """)
        rows = cur.fetchall()
    for r in rows:
        print(f"{r['id']:>3} | {r['title']:<22} | hours={r['hours']:<3} | dept={r['dept']:<12} | ${r['price']}")

def list_enrollments():
    with psycopg.connect(DATABASE_URL, row_factory=dict_row) as conn, conn.cursor() as cur:
        cur.execute("""
            SELECT s.first_name, s.last_name, s.email, c.title AS course, e.grade, e.enrolled_at
            FROM enrollments e
            JOIN students s ON s.id=e.student_id
            JOIN courses  c ON c.id=e.course_id
            ORDER BY e.enrolled_at DESC;
        """)
        rows = cur.fetchall()
    for r in rows:
        full_name = f"{r['first_name']} {r['last_name']}"
        print(f"{full_name:<20} | {r['email']:<22} | {r['course']:<22} | grade={r['grade']} | {r['enrolled_at']}")

def show_reports():
    print("\n📊 Top courses:")
    for r in reports.top_courses_by_enrollment(10):
        print(f"  - {r['title']}: {r['enroll_count']} enrollments")

    print("\n📈 Average grade per course:")
    for r in reports.avg_grade_per_course():
        print(f"  - {r['title']}: avg={r['avg_grade']} (n={r['graded_count']})")

    print("\n💰 Revenue (sum of course prices per enrollment):")
    print(f"  Total: ${reports.academy_revenue()}")

    print("\n👩‍🎓 Most active students:")
    for r in reports.active_students(10):
        print(f"  - {r['full_name']}: {r['course_count']} course(s)")

    print("\n🏆 Best-selling courses:")
    for r in reports.best_selling_courses(10):
        print(f"  - {r['title']}: revenue=${r['revenue']} ({r['enroll_count']} enrollments)")

    print("\n🔥 Topic trends (by dept):")
    for r in reports.topic_trends(10):
        print(f"  - {r['dept']}: {r['enroll_count']} enrollments")

def menu():
    while True:
        print("""
======== Online Academy (psycopg) ========
1) Add student
2) Add course
3) Enroll student in course (transactional)
4) Grade & feedback
5) List students
6) List courses
7) List enrollments
8) Reports
0) Exit
""")
        choice = input("Select: ").strip()
        if choice == "1":
            add_student(input("First name: "), input("Last name: "), input("Email: "))
        elif choice == "2":
            add_course(
                input("Title: "),
                int(input("Hours: ")), 
                float(input("Price: ")), 
                input("Department (dept): ")
            )
        elif choice == "3":
            enroll(input("Student email: "), input("Course title: "))
        elif choice == "4":
            grade(
                input("Student email: "),
                input("Course title: "),
                int(input("Grade (integer, e.g., 18): ")),
                input("Feedback (optional): ") or None
            )
        elif choice == "5":
            list_students()
        elif choice == "6":
            list_courses()
        elif choice == "7":
            list_enrollments()
        elif choice == "8":
            show_reports()
        elif choice == "0":
            print("Bye!"); sys.exit(0)
        else:
            print("Unknown option.")

if __name__ == "__main__":
    menu()
