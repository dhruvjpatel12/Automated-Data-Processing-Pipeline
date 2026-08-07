# data_exporter.py
# Module 4: Exports processed data and prints a business summary
# Author: Dhruv Patel

import pandas as pd


class DataExporter:
    """
    Handles exporting processed data and printing analytical summaries.
    Single responsibility: EXPORT and REPORT only.
    """

    def __init__(self, df: pd.DataFrame):
        self.df = df.copy()

    def export_to_csv(self, output_path: str):
        """Save the processed DataFrame to a CSV file."""
        self.df.to_csv(output_path, index=False)
        print(f"\n[DataExporter] Exported {len(self.df)} rows to '{output_path}'")

    def print_summary(self):
        """Print a business intelligence summary of the processed data."""
        print("\n" + "=" * 50)
        print("   PIPELINE SUMMARY REPORT")
        print("=" * 50)

        total_revenue = self.df['total_value'].sum()
        total_orders  = len(self.df)
        avg_order_val = self.df['total_value'].mean()

        print(f"  Total Completed Orders : {total_orders}")
        print(f"  Total Revenue          : ₹{total_revenue:,.0f}")
        print(f"  Average Order Value    : ₹{avg_order_val:,.0f}")

        print("\n  Revenue by Region:")
        region_revenue = (
            self.df.groupby('region')['total_value']
            .sum()
            .sort_values(ascending=False)
        )
        for region, rev in region_revenue.items():
            print(f"    {region:<10}: ₹{rev:>10,.0f}")

        print("\n  Top 3 Products by Revenue:")
        product_revenue = (
            self.df.groupby('product')['total_value']
            .sum()
            .sort_values(ascending=False)
            .head(3)
        )
        for product, rev in product_revenue.items():
            print(f"    {product:<15}: ₹{rev:>10,.0f}")

        print("\n  Order Value Distribution:")
        category_counts = self.df['value_category'].value_counts()
        for cat, count in category_counts.items():
            print(f"    {cat:<10}: {count} orders")

        print("=" * 50)
