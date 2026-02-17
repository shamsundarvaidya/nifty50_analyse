import sqlite3
import pandas as pd


def get_instruments(db_path: str) -> pd.DataFrame:
    """
    Read instruments table from SQLite DB and return as pandas DataFrame.

    Args:
        db_path (str): Path to SQLite database file.

    Returns:
        pd.DataFrame: DataFrame containing all rows from instruments table.
    """
    query = "SELECT * FROM instruments"
    with sqlite3.connect(db_path) as conn:
        df = pd.read_sql_query(query, conn)
    return df


def get_instrument_id_by_symbol(db_path: str, symbol: str) -> int | None:
    """
    Get instrument_id for a given symbol from the instruments table.

    Args:
        db_path (str): Path to SQLite database file.
        symbol (str): Symbol to look up.

    Returns:
        int | None: instrument_id if found, else None.
    """
    query = "SELECT instrument_id FROM instruments WHERE symbol = ?"
    with sqlite3.connect(db_path) as conn:
        cursor = conn.execute(query, (symbol,))
        result = cursor.fetchone()
        return result[0] if result else None
    
    
