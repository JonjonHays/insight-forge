from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


@dataclass
class ChartSpec:
    title: str
    chart_type: str
    payload: dict[str, Any] = field(default_factory=dict)


def build_sales_trend_chart(data: list[dict[str, Any]]) -> ChartSpec:
    """
    How to implement this module:
    - Build time-series line chart payload.
    - Decide date-axis formatting and missing-date behavior.

    Docs:
    - Plotly Express: https://plotly.com/python/plotly-express/
    - Streamlit charts: https://docs.streamlit.io/
    """

    raise NotImplementedError(
        "TODO[visualization.build_sales_trend_chart]: Implement chart generation."
    )


def build_product_comparison_chart(data: list[dict[str, Any]]) -> ChartSpec:
    raise NotImplementedError(
        "TODO[visualization.build_product_comparison_chart]: Implement product comparison visualization."
    )


def build_region_analysis_chart(data: list[dict[str, Any]]) -> ChartSpec:
    raise NotImplementedError(
        "TODO[visualization.build_region_analysis_chart]: Implement regional analysis visualization."
    )


def build_customer_segmentation_chart(data: list[dict[str, Any]]) -> ChartSpec:
    raise NotImplementedError(
        "TODO[visualization.build_customer_segmentation_chart]: Implement segmentation visualization."
    )
