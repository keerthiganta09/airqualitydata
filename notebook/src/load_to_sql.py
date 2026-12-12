
import pandas as pd
import sqlite3
from pathlib import Path

# Get project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def load_to_sql():

    # File paths
    input_path = PROJECT_ROOT / "data" / "processed" / "air_quality_cleaned.csv"
    database_path = PROJECT_ROOT / "data" / "processed" / "air_quality.db"

    print("Starting SQL data loading...")

    # Read cleaned CSV
    df = pd.read_csv(input_path)

    # Connect to SQLite database
    conn = sqlite3.connect(database_path)

    # Load data into SQL table
    df.to_sql("air_quality", conn, if_exists="replace", index=False)

    # Verify record count
    cursor = conn.cursor()
    cursor.execute("SELECT COUNT(*) FROM air_quality")

    total_records = cursor.fetchone()[0]

    print("Data loaded into SQLite successfully!")
    print("Total records in database:", total_records)

    conn.close()


if __name__ == "__main__":
    load_to_sql()
