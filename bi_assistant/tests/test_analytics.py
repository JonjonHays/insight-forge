from __future__ import annotations

import pytest

from bi_assistant.analytics import (
    AnalyticsQuery,
    compare_products,
    compare_regions,
    compute_statistical_measures,
    get_sales_trends,
    segment_customers,
)


def test_analytics_query_dataclass_defaults() -> None:
    query = AnalyticsQuery(question="Show monthly sales trends")
    assert query.question == "Show monthly sales trends"
    assert query.date_granularity is None


@pytest.mark.parametrize(
    "fn",
    [
        get_sales_trends,
        compare_products,
        compare_regions,
        segment_customers,
        compute_statistical_measures,
    ],
)
def test_analytics_functions_raise_not_implemented(fn) -> None:
    query = AnalyticsQuery(question="placeholder")
    with pytest.raises(NotImplementedError):
        fn(df=None, query=query)
