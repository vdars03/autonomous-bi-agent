from sqlalchemy import create_engine
from faker import Faker
import pandas as pd
import random

DB_URL = "postgresql://localhost/bi_agent"

engine = create_engine(DB_URL)
fake = Faker()

customers = []

for i in range(10000):
    customers.append({
        "customer_id": i + 1,
        "name": fake.name(),
        "city": fake.city(),
        "state": fake.state(),
        "age": random.randint(18, 80)
    })

customers_df = pd.DataFrame(customers)

customers_df.to_sql(
    "customers",
    engine,
    if_exists="replace",
    index=False
)

categories = [
    "Electronics",
    "Clothing",
    "Home",
    "Sports",
    "Books"
]

products = []

for i in range(1000):
    products.append({
        "product_id": i + 1,
        "category": random.choice(categories),python app/db_setup.py
        "price": round(random.uniform(10, 1000), 2)
    })

products_df = pd.DataFrame(products)

products_df.to_sql(
    "products",
    engine,
    if_exists="replace",
    index=False
)

print("Database created successfully.")
print("Customers:", len(customers_df))
print("Products:", len(products_df))