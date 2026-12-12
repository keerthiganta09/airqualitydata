
import pandas as pd
from pathlib import Path

# Get the main project folder
PROJECT_ROOT = Path(__file__).resolve().parents[2]


def clean_data(df):

    # Create a working copy
    clean_df = df.copy()

    # Convert Date column
    clean_df["Date"] = pd.to_datetime(
        clean_df["Date"], errors="coerce"
    )

    # Remove duplicate records
    clean_df = clean_df.drop_duplicates()

    # Identify pollutant columns
    pollutant_columns = [
        "PM2.5", "PM10", "NO", "NO2", "NOx",
        "NH3", "CO", "SO2", "O3",
        "Benzene", "Toluene", "Xylene"
    ]

    # Fill missing values using city-wise median
    for col in pollutant_columns:
        if col != "Xylene":
            clean_df[col] = clean_df.groupby("City")[col].transform(
                lambda x: x.fillna(x.median())
            )

    # Save processed dataset
    output_folder = PROJECT_ROOT / "data" / "processed"
    output_folder.mkdir(parents=True, exist_ok=True)

    output_path = output_folder / "air_quality_cleaned.csv"

    clean_df.to_csv(output_path, index=False)

    print("Data cleaning completed!")
    print("Saved file:", output_path)
    print("Records:", len(clean_df))
    print("Remaining missing values:")
    print(clean_df[pollutant_columns].isnull().sum())

    return clean_df
