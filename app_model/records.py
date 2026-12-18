
from pathlib import Path
import pandas as pd

PATH = Path(__file__).parent.parent / "DATA" / "raw.csv"


def load_data(conn):
    """Load data from raw.csv into the database."""
    df = pd.read_csv(PATH)
    df.to_sql("records", conn, if_exists="replace", index=False)
    print(f"Loaded {len(df)} records into the database.")


def initialize_records(conn):
    """Create and seed the records table if it does not exist."""
    table_exists = conn.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'records'"
    ).fetchone()
    if table_exists is None:
        load_data(conn)


def get_all_records(conn):
    """Retrieve all records from the database."""
    df = pd.read_sql("SELECT * FROM records", conn)
    return df


def add_record(conn, country, continent, cases, deaths, population):
    """Add a new country record to the database."""
    cursor = conn.cursor()

    cursor.execute(
        "SELECT country FROM records WHERE country = ?",
        (country,)
    )

    if cursor.fetchone():
        return False

    cursor.execute(
        """INSERT INTO records
        (country, continent, cases, deaths, population)
        VALUES (?, ?, ?, ?, ?)""",
        (country, continent, cases, deaths, population)
    )

    conn.commit()
    return True


def update_record(conn, country, continent, cases, deaths, population):
    """Update an existing country record."""
    cursor = conn.cursor()

    cursor.execute(
        """UPDATE records
        SET continent = ?, cases = ?, deaths = ?, population = ?
        WHERE country = ?""",
        (continent, cases, deaths, population, country)
    )

    conn.commit()
    return cursor.rowcount > 0


def delete_record(conn, country):
    """Delete a country record from the database."""
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM records WHERE country = ?",
        (country,)
    )

    conn.commit()
    return cursor.rowcount > 0
