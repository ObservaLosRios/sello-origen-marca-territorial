"""SQLite writer implementation."""
from __future__ import annotations

import sqlite3
from pathlib import Path

import pandas as pd

from src.etl.contracts import DataWriter


class SQLiteWriter(DataWriter):
    """Persists DataFrames into SQLite tables."""

    def __init__(self, db_path: Path, table_name: str):
        self._db_path = db_path
        self._db_path.parent.mkdir(parents=True, exist_ok=True)
        self._table_name = table_name

    def write(self, df: pd.DataFrame) -> None:
        with sqlite3.connect(self._db_path) as conn:
            df.to_sql(self._table_name, conn, if_exists="replace", index=False)
