from __future__ import annotations

from src.etl.config import ETLConfig
from src.etl.data_sources.csv_loader import CSVLoader
from src.etl.pipeline.runner import ETLPipeline
from src.etl.repositories.csv_writer import CSVWriter
from src.etl.repositories.sqlite_writer import SQLiteWriter
from src.etl.transformers.sello_transformer import SelloTransformer


def build_pipeline(config: ETLConfig) -> ETLPipeline:
    """Wire dependencies together following SOLID-friendly contracts."""

    loader = CSVLoader(config.raw_csv)
    transformer = SelloTransformer()
    writers = [
        CSVWriter(config.clean_csv),
        SQLiteWriter(config.sqlite_db, config.table_name),
    ]
    return ETLPipeline(loader=loader, transformer=transformer, writers=writers)


def main() -> None:
    config = ETLConfig.default()
    pipeline = build_pipeline(config)
    pipeline.run()


if __name__ == "__main__":
    main()
