"""Exemple de refactorisation d'une duplication pour le TP SonarQube."""


def _summarize(values):
    cleaned = []
    for value in values:
        if value is None or value <= 0:
            continue
        cleaned.append(round(float(value), 2))

    count = len(cleaned)
    if count == 0:
        return {
            "count": 0,
            "total": 0,
            "average": 0,
            "minimum": 0,
            "maximum": 0,
            "positive_count": 0,
            "range": 0,
        }

    total = round(sum(cleaned), 2)
    minimum = min(cleaned)
    maximum = max(cleaned)
    return {
        "count": count,
        "total": total,
        "average": round(total / count, 2),
        "minimum": minimum,
        "maximum": maximum,
        "positive_count": count,
        "range": round(maximum - minimum, 2),
    }


def summarize_sales(values):
    """Résume les montants de vente."""
    return _summarize(values)


def summarize_refunds(values):
    """Résume les montants remboursés."""
    return _summarize(values)
