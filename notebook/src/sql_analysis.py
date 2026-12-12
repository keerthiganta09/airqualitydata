
import sqlite3
from pathlib import Path

# Project root directory
PROJECT_ROOT = Path(__file__).resolve().parents[2]

DATABASE_PATH = PROJECT_ROOT / "data" / "processed" / "air_quality.db"


def run_sql_analysis():

    conn = sqlite3.connect(DATABASE_PATH)

    print("\n1. TOP 10 CITIES BY AVERAGE AQI")

    query1 = """
    SELECT City, ROUND(AVG(AQI), 2) AS average_aqi
    FROM air_quality
    GROUP BY City
    ORDER BY average_aqi DESC
    LIMIT 10;
    """

    print(conn.execute(query1).fetchall())

    print("\n2. HYDERABAD AQI SUMMARY")

    query2 = """
    SELECT
        ROUND(AVG(AQI), 2) AS average_aqi,
        MAX(AQI) AS maximum_aqi,
        MIN(AQI) AS minimum_aqi
    FROM air_quality
    WHERE City = 'Hyderabad';
    """

    print(conn.execute(query2).fetchall())

    print("\n3. YEAR-WISE AVERAGE AQI")

    query3 = """
    SELECT
        strftime('%Y', Date) AS year,
        ROUND(AVG(AQI), 2) AS average_aqi
    FROM air_quality
    GROUP BY year
    ORDER BY year;
    """

    print(conn.execute(query3).fetchall())

    print("\n4. AQI CATEGORY DISTRIBUTION")

    query4 = """
    SELECT AQI_Bucket, COUNT(*) AS total_records
    FROM air_quality
    WHERE AQI_Bucket IS NOT NULL
    GROUP BY AQI_Bucket
    ORDER BY total_records DESC;
    """

    print(conn.execute(query4).fetchall())

    print("\n5. TOP 10 CITIES BY AVERAGE PM2.5")

    query5 = """
    SELECT City, ROUND(AVG("PM2.5"), 2) AS average_pm25
    FROM air_quality
    GROUP BY City
    ORDER BY average_pm25 DESC
    LIMIT 10;
    """

    print(conn.execute(query5).fetchall())

    conn.close()


if __name__ == "__main__":
    run_sql_analysis()
