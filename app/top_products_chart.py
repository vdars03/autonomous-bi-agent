import os

from sqlalchemy import create_engine, text

from app.chart_generator import create_bar_chart

DB_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://localhost/bi_agent"
)

engine = create_engine(DB_URL)


def build_top_products_chart():
    query = """
    SELECT
        product_id,
        SUM(quantity) AS total_sales
    FROM orders
    GROUP BY product_id
    ORDER BY total_sales DESC
    LIMIT 10
    """

    with engine.connect() as conn:
        rows = conn.execute(text(query)).fetchall()

    labels = []
    values = []

    for row in rows:
        labels.append(str(row[0]))
        values.append(int(row[1]))

    create_bar_chart(
        labels,
        values,
        "top_products.png"
    )

    return {
        "products": labels,
        "sales": values
    }