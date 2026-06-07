from app.revenue_analysis import monthly_revenue

import matplotlib.pyplot as plt


def build_revenue_chart():

    rows = monthly_revenue()

    months = []
    revenues = []

    for row in rows:
        months.append(row[0].strftime("%Y-%m"))
        revenues.append(float(row[1]))

    plt.figure(figsize=(12, 5))

    plt.plot(months, revenues)

    plt.xticks(rotation=45)

    plt.title("Monthly Revenue Trend")

    plt.tight_layout()

    plt.savefig("charts/revenue_trend.png")

    plt.close()

    return {
        "months": months,
        "revenues": revenues
    }