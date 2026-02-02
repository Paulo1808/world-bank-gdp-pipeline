import pandas as pd
import os
from glob import glob
import pyodbc

PROCESSED_DIR = "data/processed"

conn_str = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=(localdb)\\MSSQLLocalDB;"
    "DATABASE=WorldBankGDP;"
    "Trusted_Connection=yes;"
)

def load_last_processed_data():
    files = glob(os.path.join(PROCESSED_DIR, "*.csv"))

    if not files:
        raise FileNotFoundError("No processed data files found.")
    
    latest_file = max(files, key=os.path.getctime)
    print(f"📂 Loading processed data from {latest_file}")

    df = pd.read_csv(latest_file)

    return df

def load_to_sql(df):
    conn = pyodbc.connect(conn_str)
    cursor = conn.cursor()

    insert_query = """

        INSERT INTO gdp_data (country_id, country_name, indicator, year, gdp_value) VALUES (?, ?, ?, ?, ?)

    """

    for _, row in df.iterrows():
        cursor.execute(insert_query, row['country_id'], row['country_name'], row['indicator'], int(row['year']), float(row['gdp_value']))

    conn.commit()
    cursor.close()
    conn.close()

    print(f"✅ Processed data saved on SQL Server database.")


if __name__ == "__main__":
        df = load_last_processed_data()
        print(f"📊 Loaded {len(df)} records to be inserted into the database.")
        load_to_sql(df)   