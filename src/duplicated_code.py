"""Exemple temporaire de duplication pour le TP SonarQube."""


def summarize_sales(values):
    cleaned = []
    for value in values:
        if value is None:
            continue
        if value < 0:
            continue
        rounded = round(float(value), 2)
        if rounded == 0:
            continue
        cleaned.append(rounded)
    count = len(cleaned)
    if count == 0:
        return {"count": 0, "total": 0, "average": 0, "minimum": 0, "maximum": 0}
    total = round(sum(cleaned), 2)
    average = round(total / count, 2)
    minimum = min(cleaned)
    maximum = max(cleaned)
    positive_count = sum(1 for value in cleaned if value > 0)
    value_range = round(maximum - minimum, 2)
    return {
        "count": count,
        "total": total,
        "average": average,
        "minimum": minimum,
        "maximum": maximum,
        "positive_count": positive_count,
        "range": value_range,
    }


def summarize_refunds(values):
    cleaned = []
    for value in values:
        if value is None:
            continue
        if value < 0:
            continue
        rounded = round(float(value), 2)
        if rounded == 0:
            continue
        cleaned.append(rounded)
    count = len(cleaned)
    if count == 0:
        return {"count": 0, "total": 0, "average": 0, "minimum": 0, "maximum": 0}
    total = round(sum(cleaned), 2)
    average = round(total / count, 2)
    minimum = min(cleaned)
    maximum = max(cleaned)
    positive_count = sum(1 for value in cleaned if value > 0)
    value_range = round(maximum - minimum, 2)
    return {
        "count": count,
        "total": total,
        "average": average,
        "minimum": minimum,
        "maximum": maximum,
        "positive_count": positive_count,
        "range": value_range,
    }
