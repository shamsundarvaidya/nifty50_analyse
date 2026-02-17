import market_data
import pipeline
from instrument_db import get_instruments

def main():
    print("Hello from nifty50-analyse!")
    # symbol = "TCS.NS"
    # start_date = "2026-01-01"
    # end_date = "2026-02-18"
    # df = market_data.fetch_price_data(symbol, start_date, end_date)
    # print(df)
    # pipeline_df = pipeline.fetch_all_instruments_price_data(
    #     db_path="market_data.db",
    #     from_date="2026-02-01",
    #     to_date="2026-02-18")
    
    # print(pipeline_df.head())
    instruments_df = get_instruments("market_data.db")
    print(instruments_df.head())
    



if __name__ == "__main__":
    main()
