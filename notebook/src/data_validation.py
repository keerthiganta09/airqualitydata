
def validate_data(df):

    print("Starting Data Validation...")

    # Check total records
    assert len(df) > 0, "Dataset is empty!"

    # Check required columns
    required_columns = [
        "City", "Date", "AQI", "AQI_Bucket",
        "PM2.5", "PM10", "NO2", "CO"
    ]

    for column in required_columns:
        assert column in df.columns, f"Missing column: {column}"

    # Check duplicate records
    duplicates = df.duplicated().sum()
    assert duplicates == 0, "Duplicate records found!"

    # Check invalid dates
    assert df["Date"].notna().all(), "Invalid dates found!"

    # Check negative pollutant values
    pollutant_columns = [
        "PM2.5", "PM10", "NO", "NO2", "NOx",
        "NH3", "CO", "SO2", "O3",
        "Benzene", "Toluene", "Xylene"
    ]

    for column in pollutant_columns:
        assert (df[column].dropna() >= 0).all(), (
            f"Negative values found in {column}"
        )

    print("All data validation checks passed!")
