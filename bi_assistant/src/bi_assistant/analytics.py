from __future__ import annotations

from dataclasses import dataclass, field
from typing import TYPE_CHECKING, Any

if TYPE_CHECKING:
    import pandas as pd


@dataclass(frozen=True)
class AnalyticsQuery:
    question: str
    date_granularity: str | None = None
    region_filter: str | None = None
    product_filter: str | None = None
    segmentation_dimension: str | None = None


@dataclass
class AnalyticsResult:
    summary_text: str
    tables: dict[str, list[dict[str, Any]]] = field(default_factory=dict)
    stats: dict[str, Any] = field(default_factory=dict)
    warnings: list[str] = field(default_factory=list)


def get_sales_trends(df: "pd.DataFrame", query: AnalyticsQuery) -> AnalyticsResult:
    """
    How to implement this module:
    Inputs:
    - df: canonical sales dataframe.
    - query.date_granularity: daily/weekly/monthly/quarterly/yearly.

    Expected output:
    - time-series aggregate with trend summary.

    Edge cases:
    - sparse date ranges
    - missing periods
    - invalid granularity fallback

    Docs:
    - GroupBy: https://pandas.pydata.org/docs/reference/groupby.html
    - Resample: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.resample.html
    """

    raise NotImplementedError(
        "TODO[analytics.get_sales_trends]: Implement period-based sales aggregation and trend summary."
    )


def compare_products(df: "pd.DataFrame", query: AnalyticsQuery) -> AnalyticsResult:
    """
    How to implement this module:
    Inputs:
    - optional region/date filters
    - optional top-N behavior

    Expected output:
    - product performance ranking + summary insights.

    Edge cases:
    - ties
    - low-sample products
    - missing product labels
    """

    raise NotImplementedError(
        "TODO[analytics.compare_products]: Implement product comparison aggregates and narrative summary."
    )


def compare_regions(df: "pd.DataFrame", query: AnalyticsQuery) -> AnalyticsResult:
    """
    How to implement this module:
    Inputs:
    - optional product/date filters

    Expected output:
    - region performance comparison and contribution shares.

    Edge cases:
    - unknown regions
    - imbalanced sample counts
    """

    raise NotImplementedError(
        "TODO[analytics.compare_regions]: Implement regional comparison and ranking metrics."
    )


def segment_customers(df: "pd.DataFrame", query: AnalyticsQuery) -> AnalyticsResult:
    """
    How to implement this module:
    Inputs:
    - segmentation dimension (age band, gender, satisfaction band)

    Expected output:
    - segment-level sales and behavior summaries.

    Edge cases:
    - custom binning for age
    - skewed segment distributions
    """

    raise NotImplementedError(
        "TODO[analytics.segment_customers]: Implement demographic segmentation analytics."
    )


def compute_statistical_measures(df: "pd.DataFrame", query: AnalyticsQuery) -> AnalyticsResult:
    """
    How to implement this module:
    Inputs:
    - filtered subset dataframe

    Expected output:
    - median, standard deviation, and optional additional statistics.

    Edge cases:
    - empty subsets
    - all-equal values

    Docs:
    - NumPy stats: https://numpy.org/doc/
    - Python statistics: https://docs.python.org/3/library/statistics.html
    """

    raise NotImplementedError(
        "TODO[analytics.compute_statistical_measures]: Implement descriptive statistics output."
    )
