import random

def find_end_chandle(data, end_price,num):
    df = data.iloc[num+1:]
    if not df.empty:
        hit = df[(df["High"] >=end_price) & (end_price >= df["Low"])]
        return hit.iloc[0]
    return None

def correlation(base_exchange, pct, side, comparison_exchanges = []):
    num = random.randint(1, len(base_exchange))
    start_chandle = base_exchange.iloc[num] 
    start_price = start_chandle["Open"]
    end_price = start_chandle["Open"] * (1 + pct / 100) if side == "Long" else start_chandle["Open"] * (1 - pct / 100)

    end_chandle_base = find_end_chandle(base_exchange, end_price,num)

    print(f"Start Price: {start_price}, End Price: {end_price}")

    print(f"Start Binance {start_chandle['Date']} to {end_chandle_base['Date']}")

    for i, exchange in enumerate(comparison_exchanges):
        end_chandle = find_end_chandle(exchange, end_price,num)
        if end_chandle is not None:
            print(f"Exchange {i}: Found matching candle at {end_chandle['Date']}")
        else:
            print(f"Exchange {i}: No matching candle found")