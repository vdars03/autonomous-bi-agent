def top_products_sql():

    return """
    SELECT
        p.category,
        SUM(o.quantity) AS total_quantity
    FROM orders o
    JOIN products p
        ON o.product_id = p.product_id
    GROUP BY p.category
    ORDER BY total_quantity DESC
    LIMIT 10
    """