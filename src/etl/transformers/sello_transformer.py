"""Domain-specific transformations for el sello de origen dataset."""
from __future__ import annotations

from typing import Sequence

import pandas as pd

from src.etl.contracts import DataTransformer


class SelloTransformer(DataTransformer):
    """Cleans and standardizes sello data."""

    _EXPECTED_COLUMNS: Sequence[str] = (
        "id",
        "nombre",
        "tipo_sello",
        "region",
        "macrozona",
        "_blank1",
        "tipo_sello_fuente",
        "_blank2",
        "_blank3",
        "url",
    )

    _OUTPUT_COLUMNS: Sequence[str] = (
        "id",
        "nombre",
        "tipo_sello",
        "region",
        "macrozona",
        "tipo_sello_fuente",
        "url",
    )

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        processed = df.copy()
        processed.columns = list(self._EXPECTED_COLUMNS)
        processed = processed[list(self._OUTPUT_COLUMNS)]

        text_cols = ["nombre", "tipo_sello", "region", "macrozona", "tipo_sello_fuente"]
        for col in text_cols:
            processed[col] = processed[col].astype(str).str.strip().replace({"nan": None})

        processed["region"] = processed["region"].str.replace("O'higgins", "O'Higgins", regex=False)
        processed["macrozona"] = processed["macrozona"].str.title()
        processed["id"] = processed["id"].astype(int)

        return processed.drop_duplicates(subset="id").reset_index(drop=True)
