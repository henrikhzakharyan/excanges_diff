import pandas as pd
from pathlib import Path

import ccxt


def get_symbol_data_kucoin(symbol, start_date, end_date, timeframe):
    data_path = Path("data") / f"{symbol}_kucoin_data_{start_date}_{end_date}.csv"

    if data_path.exists():
        return pd.read_csv(data_path)

    ccxt_symbol = symbol.replace("USDT", "/USDT") if "/" not in symbol else symbol

    exchange = ccxt.kucoin({
        "enableRateLimit": True,
        "options": {
            "defaultType": "swap",  
        },
    })
    since_ms = int(pd.Timestamp(start_date, tz="UTC").timestamp() * 1000)
    end_ms = int(pd.Timestamp(end_date, tz="UTC").timestamp() * 1000)
    all_rows = []
    current = since_ms
    while current < end_ms:
        candles = exchange.fetch_ohlcv(ccxt_symbol, timeframe=timeframe, since=current, limit=1000)
        if not candles:
            break
        for ts, o, h, l, c, v in candles:
            if ts >= end_ms:
                break
            all_rows.append((ts, o, h, l, c, v))
        last_ts = candles[-1][0]
        if last_ts <= current:
            break
        current = last_ts + 1
    if not all_rows:
        return pd.DataFrame(columns=["Symbol", "Date", "Open", "High", "Low", "Close", "Volume"])
    df = pd.DataFrame(all_rows, columns=["Date", "Open", "High", "Low", "Close", "Volume"])
    df["Date"] = pd.to_datetime(df["Date"], unit="ms",).dt.strftime("%Y-%m-%d %H:%M:%S%z")
    df["Symbol"] = symbol
    df[["Open", "High", "Low", "Close", "Volume"]] = df[["Open", "High", "Low", "Close", "Volume"]].astype(float)
    df = df[["Symbol", "Date", "Open", "High", "Low", "Close", "Volume"]]
    print("kucoin data fetched")
    df.to_csv(data_path, index=False)
    return df
