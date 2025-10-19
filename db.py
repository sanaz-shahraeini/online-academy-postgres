# db.py
import os
from dotenv import load_dotenv
import psycopg

# Load environment variables from .env
load_dotenv()

def _build_dsn() -> str:
    """Build DATABASE_URL from env vars with sensible defaults."""
    url = os.getenv("DATABASE_URL")
    if url:
        return url
    host = os.getenv("POSTGRES_HOST")
    port = os.getenv("POSTGRES_PORT")
    db   = os.getenv("POSTGRES_DB")
    user = os.getenv("POSTGRES_USER")
    pwd  = os.getenv("POSTGRES_PASSWORD")
    pwd_part = f":{pwd}" if pwd else ""
    return f"postgresql://{user}{pwd_part}@{host}:{port}/{db}"

# Public constant for use by the app
DATABASE_URL = _build_dsn()

def check_connection() -> bool:
    """Try to connect and run a trivial query. Return True on success, else False."""
    try:
        with psycopg.connect(DATABASE_URL) as conn, conn.cursor() as cur:
            cur.execute("SELECT 1;")
            cur.fetchone()
        return True
    except Exception as e:
        print(f"DB connection failed: {e}")
        return False
