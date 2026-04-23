from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pandas as pd


REQUIRED_COLUMNS = [
    "Date",
    "Product",
    "Region",
    "Sales",
    "Customer_Age",
    "Customer_Gender",
    "Customer_Satisfaction",
]


@dataclass(frozen=True)
class DataLoadConfig:
    raw_path: Path
    processed_path: Path
    date_column: str = "Date"


def load_sales_data(config: DataLoadConfig) -> "pd.DataFrame":
    """
    How to implement this module:
    - Read CSV and normalize column names.
    - Parse Date as datetime.
    - Coerce Sales, Customer_Age, Customer_Satisfaction to numeric.
    - Handle missing/invalid values explicitly.

    Docs:
    - Pandas IO: https://pandas.pydata.org/docs/reference/io.html
    - Pandas to_datetime: https://pandas.pydata.org/docs/reference/api/pandas.to_datetime.html
    """

    raise NotImplementedError(
        "TODO[data_loader.load_sales_data]: Implement robust CSV loading, parsing, and cleanup."
    )


def validate_sales_schema(df: "pd.DataFrame") -> None:
    """
    How to implement this module:
    - Verify REQUIRED_COLUMNS are present.
    - Validate type expectations and nullable policy.
    - Raise ValueError with actionable messages.

    Docs:
    - Pandas dtypes: https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.dtypes.html
    """

    raise NotImplementedError(
        "TODO[data_loader.validate_sales_schema]: Implement schema and dtype validation checks."
    )


def build_sales_summary(df: "pd.DataFrame") -> dict:
    """
    How to implement this module:
    - Create a lightweight summary dictionary for quick app startup.
    - Include row count, date range, distinct products/regions, and core descriptive stats.
    - Keep format JSON-serializable.
    """

    raise NotImplementedError(
        "TODO[data_loader.build_sales_summary]: Implement processed summary artifact generation."
    )
