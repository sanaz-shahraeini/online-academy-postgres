# PostgreSQL with psql (Windows)

This guide shows how to connect to PostgreSQL using SQL Shell (psql), create the `onlineAcademy` database, create tables, and seed data using the SQL files in this repo.

- Project root: `d:\onlineAcademy\`
- SQL files: `init_db.sql`, `seed.sql`

## 1) Open SQL Shell (psql)

- Launch "SQL Shell (psql)" from Start Menu.
- When prompted, press Enter to accept defaults unless you need different values:
  - Server: `localhost` (press Enter)
  - Database: `postgres` (press Enter)
  - Port: `5432` (press Enter)
  - Username: `postgres` (or your admin user)
  - Password: enter your password

If you see an error like "could not translate host name": make sure Server is `localhost` and the PostgreSQL service is running (see Troubleshooting below).

## 2) Create the database

Run these commands in psql:

```sql
-- Create the database (quoted to preserve name casing if desired)
CREATE DATABASE "onlineAcademy";

-- List databases to confirm
\l

-- Connect to the new database
\c "onlineAcademy";
```

## 3) Create tables and seed data

With psql connected to `onlineAcademy`, run the repo SQL files using `\i` (include):

```sql
-- Use a full path. Forward slashes are OK on Windows in psql.
\i 'd:/onlineAcademy/init_db.sql'
\i 'd:/onlineAcademy/seed.sql'
```

Notes:
- You can also use backslashes, but quote the path: `'d:\\onlineAcademy\\init_db.sql'`.
- If an error occurs, psql will stop or continue depending on the script. Read the error output for the failing statement.

## 4) Verify data

Use simple queries to verify tables and rows exist (examples):

```sql
\dt               -- list tables
SELECT * FROM some_table LIMIT 5;  -- adjust to your tables
```

## 5) Alternative: PowerShell commands

If you prefer running from a terminal (after `psql` is on PATH):

```powershell
# Set password only for this PowerShell session
$env:PGPASSWORD = 'your_password'

# Create DB
psql -h localhost -U postgres -d postgres -c 'CREATE DATABASE "onlineAcademy";'

# Run SQL files
psql -h localhost -U postgres -d onlineAcademy -f d:\onlineAcademy\init_db.sql
psql -h localhost -U postgres -d onlineAcademy -f d:\onlineAcademy\seed.sql
```

## Troubleshooting

- Service not running:
  - Open `services.msc` → find `postgresql-x64-<version>` → Start it.
- Wrong server/host:
  - Use `localhost` at the psql Server prompt.
- Authentication failures:
  - Verify username/password. Ensure `pg_hba.conf` allows local connections.
- File path issues in `\i`:
  - Use absolute paths and quotes, e.g. `'d:/onlineAcademy/init_db.sql'`.
- `psql` not recognized in PowerShell:
  - Add `C:\\Program Files\\PostgreSQL\\<version>\\bin` to PATH, reopen terminal.

## Uninstall/cleanup (optional)

If you need to drop and recreate the DB:

```sql
-- Connect to "postgres" first, not the target DB
\c postgres
SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE datname = 'onlineAcademy';
DROP DATABASE IF EXISTS "onlineAcademy";
CREATE DATABASE "onlineAcademy";
\c "onlineAcademy";
\i 'd:/onlineAcademy/init_db.sql'
\i 'd:/onlineAcademy/seed.sql'
```

---

If anything fails, copy the exact error text and we’ll fix it quickly.
