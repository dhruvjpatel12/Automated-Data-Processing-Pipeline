# pipeline.py
# Main orchestrator — runs all pipeline stages in sequence
# Author: Dhruv Patel

from data_loader      import DataLoader
from data_cleaner     import DataCleaner
from data_transformer import DataTransformer
from data_exporter    import DataExporter


def run_pipeline(input_file: str, output_file: str):
    """
    Runs the complete data processing pipeline:
    Load → Clean → Transform → Export

    Args:
        input_file  : Path to the raw CSV input file
        output_file : Path to save the processed output CSV
    """

    print("=" * 50)
    print("   AUTOMATED DATA PROCESSING PIPELINE")
    print("=" * 50)

    # Stage 1: Load
    loader   = DataLoader(input_file)
    raw_df   = loader.load()
    loader.preview(rows=3)

    # Stage 2: Clean
    cleaner  = DataCleaner(raw_df)
    clean_df = cleaner.clean()

    # Stage 3: Transform
    transformer    = DataTransformer(clean_df)
    processed_df   = transformer.transform()

    # Stage 4: Export
    exporter = DataExporter(processed_df)
    exporter.export_to_csv(output_file)
    exporter.print_summary()

    print("\n[Pipeline] All stages completed successfully.")


if __name__ == "__main__":
    run_pipeline(
        input_file="../Data/sample_data.csv",
        output_file="../Data/processed_output.csv"
    )