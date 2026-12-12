"""Core data-quality analysis functions."""

from __future__ import annotations

from typing import Any

import pandas as pd


def analyze_dataframe(dataframe: pd.DataFrame) -> dict[str, Any]:
    """Return a data-quality report for a pandas DataFrame.

    The input is not modified.
    """
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("dataframe must be a pandas DataFrame")

    rows, columns = dataframe.shape
    missing_by_column = dataframe.isna().sum()
    duplicate_rows = int(dataframe.duplicated().sum())

    column_details = []
    for name in dataframe.columns:
        series = dataframe[name]
        missing = int(series.isna().sum())
        column_details.append(
            {
                "column": str(name),
                "dtype": str(series.dtype),
                "missing": missing,
                "missing_percent": round((missing / rows) * 100, 2) if rows else 0.0,
                "unique": int(series.nunique(dropna=True)),
            }
        )

    numeric = dataframe.select_dtypes(include="number")
    numeric_summary = (
        numeric.describe().round(3).to_dict()
        if not numeric.empty
        else {}
    )

    total_cells = rows * columns
    missing_cells = int(missing_by_column.sum())

    return {
        "rows": rows,
        "columns": columns,
        "duplicate_rows": duplicate_rows,
        "missing_cells": missing_cells,
        "missing_percent": round((missing_cells / total_cells) * 100, 2)
        if total_cells
        else 0.0,
        "column_details": column_details,
        "numeric_summary": numeric_summary,
    }


def remove_duplicates(dataframe: pd.DataFrame) -> pd.DataFrame:
    """Return a copy with duplicate rows removed, keeping the first occurrence."""
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("dataframe must be a pandas DataFrame")
    return dataframe.drop_duplicates().reset_index(drop=True)
