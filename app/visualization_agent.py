from app.top_products_chart import build_top_products_chart
from app.revenue_chart import build_revenue_chart


def generate_visualization(question):

    q = question.lower()

    if "product" in q:
        build_top_products_chart()

        return "charts/top_products.png"

    if "revenue" in q:
        build_revenue_chart()

        return "charts/revenue_trend.png"

    return ""