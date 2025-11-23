"""CSV writer implementation."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.etl.contracts import DataWriter


class CSVWriter(DataWriter):
    """Writes DataFrames to CSV."""

    def __init__(self, destination: Path):
        self._destination = destination
        self._destination.parent.mkdir(parents=True, exist_ok=True)

    def write(self, df: pd.DataFrame) -> None:
        df.to_csv(self._destination, index=False)
