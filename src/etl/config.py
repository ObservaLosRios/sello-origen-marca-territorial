"""Configuration helpers for the sello de origen ETL."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class ETLConfig:
    """Holds filesystem locations and table metadata."""

    raw_csv: Path
    clean_csv: Path
    sqlite_db: Path
    table_name: str = "sellos"

    @staticmethod
    def default(base_dir: Path | None = None) -> "ETLConfig":
        base_path = base_dir or Path(__file__).resolve().parents[2]
        data_dir = base_path / "data"
        return ETLConfig(
            raw_csv=data_dir / "raw" / "dataset_sello_origen.csv",
            clean_csv=data_dir / "processed" / "sello_origen_limpio.csv",
            sqlite_db=data_dir / "warehouse" / "sellos.db",
        )
