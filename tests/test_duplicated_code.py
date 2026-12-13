from src.duplicated_code import summarize_refunds, summarize_sales


def test_summarize_sales_returns_metrics():
    result = summarize_sales([10, 20, None, -1, 0])

    assert result == {
        "count": 2,
        "total": 30,
        "average": 15,
        "minimum": 10,
        "maximum": 20,
        "positive_count": 2,
        "range": 10,
    }


def test_summarize_refunds_handles_empty_values():
    assert summarize_refunds([None, -3, 0]) == {
        "count": 0,
        "total": 0,
        "average": 0,
        "minimum": 0,
        "maximum": 0,
        "positive_count": 0,
        "range": 0,
    }
