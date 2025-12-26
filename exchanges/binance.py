import warnings
warnings.filterwarnings("ignore")
from binance.client import Client
from binance.enums import HistoricalKlinesType
from datetime import datetime, timedelta
import pandas as pd
import os
from pathlib import Path

key =""
secret =""
client = Client(key, secret)


def get_symbol_data_binance(symbol, start_date, end_date, timeframe):
    data_path = Path("data") / f"{symbol}_binance_data_{start_date}_{end_date}.csv"

    if data_path.exists():
        return pd.read_csv(data_path)
    
    klines = client.get_historical_klines(symbol, timeframe, start_date, end_date, klines_type=HistoricalKlinesType.FUTURES)
    klines = pd.DataFrame(klines, columns=['Date', 'Open', 'High', 'Low', 'Close', 'Volume', 
                                          'close_time', 'quote_asset_volume', 'number_of_trades', 
                                          'taker_buy_base_asset_volume', 'taker_buy_quote_asset_volume', 'ignore'])
    klines['Date'] = pd.to_datetime(klines['Date'], unit='ms').dt.strftime('%Y-%m-%d %H:%M:%S%z')
    klines['Symbol'] = symbol
    klines[['Open', 'High', 'Low', 'Close', 'Volume']] = klines[['Open', 'High', 'Low', 'Close', 'Volume']].astype(float)
    klines = klines[['Symbol', 'Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
    print("binance data fetched")
    klines.to_csv(f'data/{symbol}_binance_data.csv', index=False)
    return klines

