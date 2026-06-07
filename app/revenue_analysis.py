import os

from sqlalchemy import create_engine, text

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://localhost/bi_agent"
)

engine = create_engine(DB_URL)


def monthly_revenue():
    query = """
    SELECT
        DATE_TRUNC('month', o.order_date) AS month,
        ROUND(
            SUM(o.quantity * p.price)::numeric,
            2
        ) AS revenue
    FROM orders o
    JOIN products p
        ON o.product_id = p.product_id
    GROUP BY month
    ORDER BY month
    """

    with engine.connect() as conn:
        rows = conn.execute(text(query)).fetchall()

    return rows