"""Pipeline orchestration for the sello ETL."""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, List

import pandas as pd

from src.etl.contracts import DataLoader, DataTransformer, DataWriter


@dataclass
class ETLPipeline:
    """Coordinates loader, transformer, and writers."""

    loader: DataLoader
    transformer: DataTransformer
    writers: Iterable[DataWriter] = field(default_factory=list)

    def run(self) -> pd.DataFrame:
        dataset = self.loader.load()
        transformed = self.transformer.transform(dataset)
        for writer in self.writers:
            writer.write(transformed)
        return transformed
