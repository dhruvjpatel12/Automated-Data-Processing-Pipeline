# data_loader.py
# Module 1: Responsible for loading raw data from CSV files
# Author: Dhruv Patel

import pandas as pd
import os


class DataLoader:
    """
    Handles loading raw data from CSV files into a DataFrame.
    Single responsibility: LOAD only — no cleaning or transformation here.
    """

    def __init__(self, filepath: str):
        self.filepath = filepath
        self.raw_data = None

    def load(self) -> pd.DataFrame:
        """Load CSV file and return a DataFrame."""
        if not os.path.exists(self.filepath):
            raise FileNotFoundError(f"File not found: {self.filepath}")

        self.raw_data = pd.read_csv(self.filepath)
        print(f"[DataLoader] Loaded {len(self.raw_data)} rows from '{self.filepath}'")
        print(f"[DataLoader] Columns: {list(self.raw_data.columns)}")
        return self.raw_data

    def preview(self, rows: int = 5):
        """Display the first N rows of raw data."""
        if self.raw_data is None:
            print("[DataLoader] No data loaded yet. Call load() first.")
            return
        print(f"\n--- Raw Data Preview (first {rows} rows) ---")
        print(self.raw_data.head(rows).to_string(index=False))
