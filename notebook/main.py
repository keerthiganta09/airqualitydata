
from src.data_ingestion import ingest_data
from src.data_cleaning import clean_data
from src.data_validation import validate_data
from src.load_to_sql import load_to_sql
from src.sql_analysis import run_sql_analysis
from src.logger_config import logger
from src.visualization import generate_visualizations

def run_pipeline():

    logger.info("Starting Air Quality ETL Pipeline...")

    # Step 1: Extract
    raw_df = ingest_data()

    # Step 2: Transform
    cleaned_df = clean_data(raw_df)

    # Step 3: Validate
    validate_data(cleaned_df)

    # Step 4: Load into SQLite
    load_to_sql()

    # Step 5: SQL Analytics
    run_sql_analysis()

    # Step 6: Generate Visualizations
    generate_visualizations()

    logger.info("ETL Pipeline Completed Successfully!")
    print("Final records:", len(cleaned_df))
    print("Final columns:", len(cleaned_df.columns))


if __name__ == "__main__":
    run_pipeline()