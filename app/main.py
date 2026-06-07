from fastapi import FastAPI, HTTPException
from sqlalchemy import create_engine, text
from sqlalchemy.exc import SQLAlchemyError
from pydantic import BaseModel
from app.sql_validator import validate_sql
from app.sql_agent import generate_sql, generate_answer
from app.query_engine import run_query
from app.multi_agent import run_multi_agent

app = FastAPI(
    title="Autonomous BI Agent",
    version="1.0"
)

DB_URL = "postgresql://localhost/bi_agent"
engine = create_engine(DB_URL)


class QuestionRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Autonomous BI Agent Running"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }


@app.get("/analytics/orders")
def total_orders():
    with engine.connect() as conn:
        result = conn.execute(
            text("SELECT COUNT(*) FROM orders")
        ).scalar()

    return {
        "total_orders": result
    }


@app.get("/analytics/revenue")
def total_revenue():
    query = """
    SELECT 
        SUM(o.quantity * p.price) AS total_revenue
    FROM orders o
    JOIN products p
        ON o.product_id = p.product_id
    """

    with engine.connect() as conn:
        result = conn.execute(text(query)).scalar()

    return {
        "total_revenue": round(float(result), 2)
    }


@app.get("/analytics/top-products")
def top_products():
    query = """
    SELECT 
        p.product_id,
        p.category,
        ROUND(SUM(o.quantity * p.price)::numeric, 2) AS revenue
    FROM orders o
    JOIN products p
        ON o.product_id = p.product_id
    GROUP BY p.product_id, p.category
    ORDER BY revenue DESC
    LIMIT 10
    """

    with engine.connect() as conn:
        rows = conn.execute(text(query)).mappings().all()

    return {
        "top_products": [dict(row) for row in rows]
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):
    result = run_multi_agent(request.question)

    return result
