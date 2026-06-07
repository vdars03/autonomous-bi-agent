from sqlalchemy import create_engine
import pandas as pd
import random
from datetime import datetime, timedelta

DB_URL = "postgresql://localhost/bi_agent"

engine = create_engine(DB_URL)

NUM_ORDERS = 100000

orders = []

start_date = datetime(2023, 1, 1)

for i in range(NUM_ORDERS):

    customer_id = random.randint(1, 10000)
    product_id = random.randint(1, 1000)

    quantity = random.randint(1, 5)

    days_offset = random.randint(0, 730)

    order_date = start_date + timedelta(days=days_offset)

    orders.append({
        "order_id": i + 1,
        "customer_id": customer_id,
        "product_id": product_id,
        "quantity": quantity,
        "order_date": order_date
    })

orders_df = pd.DataFrame(orders)

orders_df.to_sql(
    "orders",
    engine,
    if_exists="replace",
    index=False
)

print("Orders created:", len(orders_df))