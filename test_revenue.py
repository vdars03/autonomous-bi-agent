from app.revenue_analysis import monthly_revenue

rows = monthly_revenue()

for row in rows[:10]:
    print(row)