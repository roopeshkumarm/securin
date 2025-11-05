from sqlalchemy import create_engine, text

# Connect to the same SQLite DB created by data_loader
DATABASE_URL = "sqlite:///weather.db"

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})

def get_connection():
    """Creates and returns a database connection."""
    return engine.connect()
