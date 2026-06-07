import statistics


def analyze_results(result):

    values = []

    for row in result:

        for item in row:

            if isinstance(item, (int, float)):
                values.append(float(item))

    if len(values) < 2:
        return {
            "count": len(values),
            "mean": values[0] if values else 0,
            "max": values[0] if values else 0,
            "min": values[0] if values else 0
        }

    return {
        "count": len(values),
        "mean": round(statistics.mean(values), 2),
        "max": round(max(values), 2),
        "min": round(min(values), 2)
    }