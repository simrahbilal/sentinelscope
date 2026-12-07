import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine, text

# .env file project ki root mein hai (sentinelscope/.env)
load_dotenv(Path(__file__).resolve().parents[2] / ".env")

DATABASE_URL = (
    f"postgresql+psycopg://{os.environ['POSTGRES_USER']}:{os.environ['POSTGRES_PASSWORD']}"
    f"@127.0.0.1:{os.getenv('POSTGRES_PORT', '5432')}/{os.environ['POSTGRES_DB']}"
)

engine = create_engine(DATABASE_URL, pool_pre_ping=True)


def check_db() -> bool:
    """Database se connect hokar SELECT 1 chalata hai. Error ki detail bahar nahi dikhata."""
    try:
        with engine.connect() as conn:
            conn.execute(text("SELECT 1"))
        return True
    except Exception:
        return False