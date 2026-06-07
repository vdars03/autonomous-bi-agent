from app.revenue_analysis import monthly_revenue


def analyze_revenue():

    rows = monthly_revenue()

    revenues = []

    for row in rows:
        revenues.append(float(row[1]))

    avg_revenue = sum(revenues) / len(revenues)

    max_revenue = max(revenues)

    max_index = revenues.index(max_revenue)

    peak_month = rows[max_index][0].strftime("%Y-%m")

    ratio = max_revenue / avg_revenue

    return {
        "peak_month": peak_month,
        "peak_revenue": round(max_revenue, 2),
        "average_revenue": round(avg_revenue, 2),
        "ratio": round(ratio, 2)
    }