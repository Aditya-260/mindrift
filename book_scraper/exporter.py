"""Export scraped data to CSV and JSON."""

import csv
import json
from pathlib import Path
from typing import Literal

import pandas as pd


class DataExporter:
    """Exports book datasets to CSV and JSON formats."""

    FIELDS = ["title", "price", "rating", "availability", "product_url"]

    def __init__(self, output_dir: str = "."):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def to_dataframe(self, records: list[dict]) -> pd.DataFrame:
        """Convert records to pandas DataFrame."""
        return pd.DataFrame(records, columns=self.FIELDS)

    def to_csv(
        self,
        records: list[dict],
        filename: str = "books_data",
    ) -> Path:
        """Export records to CSV file."""
        df = self.to_dataframe(records)
        path = self.output_dir / f"{filename}.csv"
        df.to_csv(path, index=False, encoding="utf-8")
        return path

    def to_json(
        self,
        records: list[dict],
        filename: str = "books_data",
        indent: int = 2,
    ) -> Path:
        """Export records to JSON file."""
        path = self.output_dir / f"{filename}.json"
        with open(path, "w", encoding="utf-8") as f:
            json.dump(records, f, indent=indent, ensure_ascii=False)
        return path

    def export(
        self,
        records: list[dict],
        filename: str = "books_data",
        format: Literal["csv", "json", "both"] = "both",
    ) -> list[Path]:
        """Export records to specified format(s)."""
        paths = []
        if format in ("csv", "both"):
            paths.append(self.to_csv(records, filename))
        if format in ("json", "both"):
            paths.append(self.to_json(records, filename))
        return paths
