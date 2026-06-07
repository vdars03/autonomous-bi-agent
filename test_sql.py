from app.sql_agent import generate_sql
from app.query_engine import run_query

question = "How many orders do we have?"

sql = generate_sql(question)

print("\nGENERATED SQL:\n")
print(sql)

print("\nRESULT:\n")

rows = run_query(sql)

print(rows)