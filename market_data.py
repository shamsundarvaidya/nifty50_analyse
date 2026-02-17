import pandas as pd
import yfinance as yf


def fetch_price_data(symbol: str, start_date: str, end_date: str) -> pd.DataFrame:
    """
    Fetch historical OHLCV data using yfinance.

    Args:
        symbol (str): Instrument symbol compatible with yfinance (e.g., 'TCS.NS')
        start_date (str): Start date in 'YYYY-MM-DD'
        end_date (str): End date in 'YYYY-MM-DD'

    Returns:
        pd.DataFrame: DataFrame with columns:
                      ['symbol', 'date', 'open', 'high', 'low', 'close', 'adjclose', 'volume']
    """

    print(f"Fetching data for {symbol} from {start_date} to {end_date}...")
    df = yf.download(
        symbol,
        start=start_date,
        end=end_date,
        progress=True,
        auto_adjust=False
    )

    if df.empty:
        return pd.DataFrame(
            columns=["symbol", "date", "open", "high", "low", "close", "adjclose", "volume"]
        )

    df = df.reset_index()

    df = df.rename(columns={
        "Date": "date",
        "Open": "open",
        "High": "high",
        "Low": "low",
        "Close": "close",
        "Adj Close": "adjclose",
        "Volume": "volume"
    })

    df["date"] = df["date"].dt.strftime("%Y-%m-%d")
    df["symbol"] = symbol

    return df[["symbol", "date", "open", "high", "low", "close", "adjclose", "volume"]]


def attach_instrument_id(price_df: pd.DataFrame, instrument_lookup_df: pd.DataFrame) -> pd.DataFrame:
    """
    Attach instrument_id to market data by matching symbol.

    Args:
        price_df (pd.DataFrame): Market data DataFrame with 'symbol' column.
        instrument_lookup_df (pd.DataFrame): DataFrame with ['symbol', 'instrument_id'].

    Returns:
        pd.DataFrame: Market data including 'instrument_id' column.
    """
    if price_df.empty:
        out = price_df.copy()
        out["instrument_id"] = pd.Series(dtype="Int64")
        return out

    if (
        instrument_lookup_df.empty
        or "symbol" not in instrument_lookup_df.columns
        or "instrument_id" not in instrument_lookup_df.columns
    ):
        out = price_df.copy()
        out["instrument_id"] = pd.Series([pd.NA] * len(out), dtype="Int64")
        return out

    out = price_df.copy()
    out["symbol"] = out["symbol"].astype(str).str.strip()

    lookup = instrument_lookup_df.copy()
    lookup["symbol"] = lookup["symbol"].astype(str).str.strip()
    lookup = lookup.drop_duplicates(subset=["symbol"])

    out = out.merge(lookup[["symbol", "instrument_id"]], on="symbol", how="left")
    out["instrument_id"] = out["instrument_id"].astype("Int64")
    return out
