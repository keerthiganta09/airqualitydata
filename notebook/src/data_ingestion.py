
import pandas as pd
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]

def ingest_data():

    input_path = PROJECT_ROOT / "data" / "raw" / "city_day.csv"

    print("Looking for dataset at:", input_path)

    if not input_path.exists():
        raise FileNotFoundError(f"Dataset not found: {input_path}")

    df = pd.read_csv(input_path)

    print("Data ingestion successful!")
    print("Total records:", len(df))
    print("Total columns:", len(df.columns))

    return df
