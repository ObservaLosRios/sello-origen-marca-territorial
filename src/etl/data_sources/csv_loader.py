"""CSV-based data loader."""
from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.etl.contracts import DataLoader


class CSVLoader(DataLoader):
    """Loads CSV files with configurable options."""

    def __init__(self, path: Path, *, encoding: str = "utf-8-sig", skip_initial_space: bool = True):
        self._path = path
        self._encoding = encoding
        self._skip_initial_space = skip_initial_space

    def load(self) -> pd.DataFrame:
        return pd.read_csv(
            self._path,
            encoding=self._encoding,
            skipinitialspace=self._skip_initial_space,
        )
