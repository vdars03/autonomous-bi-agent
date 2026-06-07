import os

from sqlalchemy import create_engine, text

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://localhost/bi_agent"
)

engine = create_engine(DB_URL)


def run_query(sql):
    with engine.connect() as conn:
        result = conn.execute(text(sql))
        rows = result.fetchall()

    clean_rows = []

    for row in rows:
        clean_rows.append(list(row))

    return clean_rows