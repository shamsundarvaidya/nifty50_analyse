import pandas as pd
from instrument_db import get_instruments
from market_data import fetch_price_data


def fetch_all_instruments_price_data(db_path: str, from_date: str, to_date: str) -> pd.DataFrame:
    """
    Loads instruments from DB, fetches OHLCV for each symbol from yfinance,
    and returns a single cumulative DataFrame.

    Requires:
      - get_instruments(db_path) -> pd.DataFrame (must include a 'symbol' column)
      - fetch_price_data(symbol, start_date, end_date) -> pd.DataFrame

    Args:
        db_path (str): Path to SQLite DB containing instruments table.
        from_date (str): Start date in 'YYYY-MM-DD'
        to_date (str): End date in 'YYYY-MM-DD'

    Returns:
        pd.DataFrame: Combined DataFrame with columns:
                      ['symbol','date','open','high','low','close','adjclose','volume']
    """
    instruments_df = get_instruments(db_path)

    if instruments_df.empty or "symbol" not in instruments_df.columns:
        return pd.DataFrame(columns=["symbol", "date", "open", "high", "low", "close", "adjclose", "volume"])

    frames: list[pd.DataFrame] = []

    for symbol in instruments_df["symbol"].dropna().astype(str).unique():
        symbol = symbol.strip()
        if not symbol:
            continue

        df = fetch_price_data(symbol, from_date, to_date)
        if not df.empty:
            frames.append(df)

    if not frames:
        return pd.DataFrame(columns=["symbol", "date", "open", "high", "low", "close", "adjclose", "volume"])

    out = pd.concat(frames, ignore_index=True)

    # Optional: ensure stable ordering
    if "date" in out.columns:
        out = out.sort_values(["symbol", "date"], kind="stable").reset_index(drop=True)

    return out
