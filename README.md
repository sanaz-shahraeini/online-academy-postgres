# Online Academy (PostgreSQL + psycopg)

A simple educational CLI app to:
- Define courses (title, hours, price, department)
- Register students
- Enroll students in courses
- Save grades and feedback
- Generate reports (average grade per course, most active students, best-selling courses, topic trends, total revenue)

## Tech Stack
- Python 3.x
- PostgreSQL
- psycopg (v3)
- python-dotenv

## Project Structure
```
.
├─ app.py            # CLI menu and basic CRUD flows
├─ reports.py        # Reporting queries
├─ db.py             # Loads .env, builds DSN, check_connection()
├─ init_db.sql       # Schema
├─ seed.sql          # Sample data
├─ POSTGRESQL_SETUP.md
├─ requirements.txt
└─ .env.example
```

## Setup

1) Create virtualenv and install dependencies:
```bash
python -m venv .venv
.\.venv\Scripts\activate
pip install -r requirements.txt
```

2) Configure `.env` (copy from `.env.example`):
```env
# Option A: single URL
DATABASE_URL=postgres://postgres:YOUR_PASSWORD@localhost:5432/onlineAcademy

# Or discrete variables (DATABASE_URL takes precedence if set)
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=onlineAcademy
POSTGRES_USER=postgres
POSTGRES_PASSWORD=YOUR_PASSWORD
```

3) Create database and run SQL (using psql):
```powershell
$env:PGPASSWORD = "YOUR_PASSWORD"
psql -h localhost -U postgres -d postgres -c 'CREATE DATABASE "onlineAcademy";'
psql -h localhost -U postgres -d onlineAcademy -f d:\onlineAcademy\init_db.sql
psql -h localhost -U postgres -d onlineAcademy -f d:\onlineAcademy\seed.sql
```

If `psql` is not recognized, see `POSTGRESQL_SETUP.md` for Windows instructions.

4) Run the app:
```bash
python app.py
```

## CLI Menu
- 1) Add student
- 2) Add course
- 3) Enroll student in course
- 4) Grade & feedback
- 5) List students
- 6) List courses
- 7) List enrollments
- 8) Reports

## Reports
- Top courses by enrollment
- Average grade per course
- Total revenue
- Most active students
- Best-selling courses (by revenue)
- Topic trends by department (`dept`)

## Troubleshooting
- **psql not found**: Add PostgreSQL bin to PATH (Windows) or use SQL Shell (psql).
- **psycopg libpq error**: `pip install "psycopg[binary]"`
- **Authentication failures**: Check `.env` (`DATABASE_URL` or `POSTGRES_*`).
- **Quick connection check**:
```bash
python -c "from db import check_connection; print('DB OK' if check_connection() else 'DB FAILED')"
```

## License
MIT
