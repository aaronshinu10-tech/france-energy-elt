import os
import pandas as pd
import requests
from sqlalchemy import create_engine, text

API_URL = (
    "https://odre.opendatasoft.com/api/explore/v2.1/catalog/datasets/"
    "eco2mix-regional-tr/records?where=consommation%20IS%20NOT%20NULL&order_by=date_heure%20DESC&limit=100"
)

def run_ingestion():
    print("Fetching validated real-time regional data from French Energy Open Data API...")
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()

    records = response.json().get("results", [])
    df = pd.DataFrame(records)
    print(f"Fetched {len(df)} records with {len(df.columns)} columns.")

    db_host = os.getenv("DB_HOST", "localhost")
    db_port = os.getenv("DB_PORT", "5433")
    db_uri = f"postgresql://admin:adminpassword@{db_host}:{db_port}/energy_dw"
    engine = create_engine(db_uri)

    with engine.begin() as conn:
        conn.execute(text("CREATE SCHEMA IF NOT EXISTS raw;"))
        conn.execute(text("DROP TABLE IF EXISTS raw.french_energy_raw CASCADE;"))

    df.to_sql(
        name="french_energy_raw",
        con=engine,
        schema="raw",
        if_exists="replace",
        index=False,
    )
    print("Successfully loaded data into raw.french_energy_raw!")

if __name__ == "__main__":
    run_ingestion()