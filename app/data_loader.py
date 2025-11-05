import pandas as pd
from sqlalchemy import create_engine

def load_csv_to_db(csv_path='testset.csv'):
    # Read CSV
    df = pd.read_csv(csv_path)

    # Clean column names (remove leading spaces)
    df.columns = df.columns.str.strip()

    # Rename datetime_utc to date for consistency
    df.rename(columns={'datetime_utc': 'date'}, inplace=True)

    # Convert date column to datetime format
    df['date'] = pd.to_datetime(df['date'], errors='coerce')

    # Drop any invalid or missing dates
    df = df.dropna(subset=['date'])

    # Add useful date columns
    df['year'] = df['date'].dt.year
    df['month'] = df['date'].dt.month
    df['day'] = df['date'].dt.day

    # Connect to SQLite database
    engine = create_engine('sqlite:///weather.db')

    # Save data into the database
    df.to_sql('weather', con=engine, if_exists='replace', index=False)

    print("✅ Data loaded successfully from testset.csv into weather.db")

if __name__ == "__main__":
    load_csv_to_db()
    