import os

from ollama import Client


OLLAMA_HOST = os.getenv(
    "OLLAMA_HOST",
    "http://localhost:11434"
)

client = Client(
    host=OLLAMA_HOST
)


def clean_sql(sql):
    sql = sql.strip()

    if sql.startswith("```"):
        lines = sql.splitlines()

        if lines and lines[0].startswith("```"):
            lines = lines[1:]

        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]

        sql = "\n".join(lines).strip()

    return sql


def generate_sql(question):
    prompt = f"""
You are a PostgreSQL expert.

Database Schema:

customers(
customer_id,
name,
city,
state,
age
)

products(
product_id,
category,
price
)

orders(
order_id,
customer_id,
product_id,
quantity,
order_date
)

Return ONLY SQL.

Question:
{question}
"""

    response = client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return clean_sql(
        response["message"]["content"]
    )


def generate_answer(question, sql, result):
    prompt = f"""
You are a business intelligence analyst.

Explain the result in one clear sentence.

Question:
{question}

SQL:
{sql}

Result:
{result}
"""

    response = client.chat(
        model="llama3.2:3b",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response["message"]["content"]