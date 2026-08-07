# data_cleaner.py
# Module 2: Responsible for cleaning and validating raw data
# Author: Dhruv Patel

import pandas as pd


class DataCleaner:
    """
    Handles all data quality issues:
    - Missing values
    - Invalid/zero quantities
    - Duplicate rows
    - Whitespace in string columns
    Single responsibility: CLEAN only.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()   # Work on a copy to preserve original
        self.issues_log = []  # Track what was cleaned

    def remove_duplicates(self):
        """Remove duplicate rows if any."""
        before = len(self.df)
        self.df.drop_duplicates(inplace=True)
        removed = before - len(self.df)
        if removed > 0:
            self.issues_log.append(f"Removed {removed} duplicate row(s)")
        return self

    def fill_missing_quantities(self, default: int = 1):
        """Fill missing quantity values with a default."""
        missing = self.df['quantity'].isna().sum()
        if missing > 0:
            self.df['quantity'] = self.df['quantity'].fillna(default)
            self.issues_log.append(f"Filled {missing} missing quantity value(s) with {default}")
        return self

    def fill_missing_names(self, default: str = "Unknown Customer"):
        """Fill missing customer names."""
        missing = self.df['customer_name'].isna().sum()
        if missing > 0:
            self.df['customer_name'] = self.df['customer_name'].fillna(default)
            self.issues_log.append(f"Filled {missing} missing customer name(s) with '{default}'")
        return self

    def remove_zero_quantity(self):
        """Remove rows where quantity is zero — no valid order."""
        before = len(self.df)
        self.df = self.df[self.df['quantity'] > 0]
        removed = before - len(self.df)
        if removed > 0:
            self.issues_log.append(f"Removed {removed} row(s) with zero quantity")
        return self

    def strip_whitespace(self):
        """Strip leading/trailing whitespace from all string columns."""
        str_cols = self.df.select_dtypes(include='object').columns
        for col in str_cols:
            self.df[col] = self.df[col].str.strip()
        self.issues_log.append("Stripped whitespace from all string columns")
        return self

    def convert_types(self):
        """Ensure correct data types for numeric and date columns."""
        self.df['quantity']   = self.df['quantity'].astype(int)
        self.df['unit_price'] = self.df['unit_price'].astype(float)
        self.df['order_date'] = pd.to_datetime(self.df['order_date'])
        self.issues_log.append("Converted quantity to int, unit_price to float, order_date to datetime")
        return self

    def clean(self) -> pd.DataFrame:
        """Run the full cleaning pipeline in the correct order."""
        print("\n[DataCleaner] Starting cleaning pipeline...")
        (self
            .remove_duplicates()
            .fill_missing_quantities()
            .fill_missing_names()
            .remove_zero_quantity()
            .strip_whitespace()
            .convert_types())
        print(f"[DataCleaner] Cleaning complete. {len(self.df)} rows remain.")
        for log in self.issues_log:
            print(f"  ✔ {log}")
        return self.df
