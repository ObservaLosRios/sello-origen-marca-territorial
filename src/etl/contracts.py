"""Common ETL protocols to enforce SOLID-friendly boundaries."""
from __future__ import annotations

from typing import Protocol

import pandas as pd


class DataLoader(Protocol):
    """Loads raw data from a source."""

    def load(self) -> pd.DataFrame:
        """Return a DataFrame with raw contents."""


class DataTransformer(Protocol):
    """Transforms raw DataFrames into analytical datasets."""

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        """Return a transformed DataFrame."""


class DataWriter(Protocol):
    """Persists datasets into sinks (files, databases, APIs, etc.)."""

    def write(self, df: pd.DataFrame) -> None:
        """Persist the provided dataset."""
