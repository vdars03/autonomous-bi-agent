def revenue_sql():

    return """
    SELECT
        SUM(o.quantity * p.price)
    AS total_revenue
    FROM orders o
    JOIN products p
        ON o.product_id = p.product_id
    """