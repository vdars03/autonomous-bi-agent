def validate_sql(sql):

    sql_upper = sql.upper()

    blocked = [
        "DROP",
        "DELETE",
        "UPDATE",
        "INSERT",
        "ALTER",
        "TRUNCATE",
        "CREATE"
    ]

    for keyword in blocked:
        if keyword in sql_upper:
            return False

    if not sql_upper.strip().startswith("SELECT"):
        return False

    return True