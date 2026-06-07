def classify_question(question):

    q = question.lower()

    if (
        "revenue" in q
        or "sales" in q
    ):
        return "revenue"

    if (
        "product" in q
        or "products" in q
    ):
        return "product"

    return "general"