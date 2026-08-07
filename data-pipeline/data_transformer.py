# data_transformer.py
# Module 3: Enriches and transforms clean data — adds calculated columns
# Author: Dhruv Patel

import pandas as pd


class DataTransformer:
    """
    Transforms clean data by adding derived columns and categorizations.
    Single responsibility: ENRICH and TRANSFORM only.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def add_total_value(self):
        """Calculate total order value = quantity × unit_price."""
        self.df['total_value'] = self.df['quantity'] * self.df['unit_price']
        print("[DataTransformer] Added 'total_value' column")
        return self

    def add_order_month(self):
        """Extract month name from order_date for grouping."""
        self.df['order_month'] = self.df['order_date'].dt.strftime('%B %Y')
        print("[DataTransformer] Added 'order_month' column")
        return self

    def add_value_category(self):
        """Categorize orders by total value into Low / Medium / High."""
        def categorize(val):
            if val >= 50000:
                return 'High'
            elif val >= 5000:
                return 'Medium'
            else:
                return 'Low'
        self.df['value_category'] = self.df['total_value'].apply(categorize)
        print("[DataTransformer] Added 'value_category' column")
        return self

    def filter_completed(self):
        """Keep only completed orders for revenue analysis."""
        before = len(self.df)
        self.df = self.df[self.df['status'] == 'completed'].copy()
        print(f"[DataTransformer] Filtered to completed orders: {len(self.df)} of {before} rows")
        return self

    def transform(self) -> pd.DataFrame:
        """Run the full transformation pipeline."""
        print("\n[DataTransformer] Starting transformation...")
        (self
            .add_total_value()
            .add_order_month()
            .add_value_category()
            .filter_completed())
        return self.df
