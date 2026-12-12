
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

# Output folder
OUTPUT_FOLDER = PROJECT_ROOT / "outputs"
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
DATA_PATH = PROJECT_ROOT / "data" / "processed" / "air_quality_cleaned.csv"


def generate_visualizations():

    df = pd.read_csv(DATA_PATH)

    print("Starting visualization generation...")

    # Convert Date column
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    # 1. Top 10 cities by average AQI
    city_aqi = (
        df.groupby("City")["AQI"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    plt.figure(figsize=(10, 6))
    city_aqi.sort_values().plot(kind="barh")
    plt.title("Top 10 Cities by Average AQI")
    plt.xlabel("Average AQI")
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER / "top_10_cities_aqi.png")
    plt.close()

    # 2. AQI category distribution
    aqi_counts = df["AQI_Bucket"].value_counts()

    plt.figure(figsize=(9, 5))
    aqi_counts.plot(kind="bar")
    plt.title("AQI Category Distribution")
    plt.xlabel("AQI Category")
    plt.ylabel("Number of Records")
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER / "aqi_category_distribution.png")
    plt.close()

    # 3. Year-wise average AQI
    df["Year"] = df["Date"].dt.year
    yearly_aqi = df.groupby("Year")["AQI"].mean()

    plt.figure(figsize=(9, 5))
    yearly_aqi.plot(kind="line", marker="o")
    plt.title("Year-wise Average AQI")
    plt.xlabel("Year")
    plt.ylabel("Average AQI")
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER / "yearly_aqi_trend.png")
    plt.close()

    # 4. Hyderabad daily AQI trend
    hyd_df = df[df["City"] == "Hyderabad"].copy()
    hyd_df = hyd_df.dropna(subset=["Date", "AQI"])
    hyd_df = hyd_df.sort_values("Date")

    plt.figure(figsize=(12, 5))
    plt.plot(hyd_df["Date"], hyd_df["AQI"])
    plt.title("Hyderabad Daily AQI Trend")
    plt.xlabel("Date")
    plt.ylabel("AQI")
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER / "hyderabad_aqi_trend.png")
    plt.close()

    # 5. Pollutant correlation heatmap
    pollutant_columns = [
        "AQI", "PM2.5", "PM10", "NO", "NO2",
        "NOx", "NH3", "CO", "SO2", "O3",
        "Benzene", "Toluene", "Xylene"
    ]

    correlation = df[pollutant_columns].corr()

    plt.figure(figsize=(12, 9))
    plt.imshow(correlation, cmap="coolwarm", aspect="auto")
    plt.colorbar(label="Correlation")
    plt.xticks(range(len(pollutant_columns)), pollutant_columns, rotation=45)
    plt.yticks(range(len(pollutant_columns)), pollutant_columns)
    plt.title("Pollutant Correlation Heatmap")
    plt.tight_layout()
    plt.savefig(OUTPUT_FOLDER / "pollutant_correlation.png")
    plt.close()

    print("All visualizations generated successfully!")
    print("Saved in:", OUTPUT_FOLDER)


if __name__ == "__main__":
    generate_visualizations()
