from exchanges import binance
from exchanges import bybit
from exchanges import gate
from exchanges import kucoin
from exchanges import bingx
from calculation.absoluteSimilarity import abs_similarity
from calculation.correlation import correlation
symbol = "BTCUSDT"
start_date = "2025-01-01"
end_date = "2025-12-01"
timeframe = "1h"
pct = 3
side = "Long"
binance_data = binance.get_symbol_data_binance(symbol, start_date, end_date, timeframe)
bybit_data = bybit.get_symbol_data_bybit(symbol, start_date, end_date, timeframe)
gate_data = gate.get_symbol_data_gate(symbol, start_date, end_date, timeframe)
kucoin_data = kucoin.get_symbol_data_kucoin(symbol, start_date, end_date, timeframe)
bingx_data = bingx.get_symbol_data_bingx(symbol, start_date, end_date, timeframe)

correlation(binance_data, pct, side, [bybit_data, gate_data, kucoin_data, bingx_data])


abs_similarity(binance_data, [bybit_data, gate_data, kucoin_data, bingx_data])

# for exchange, stats in dic.items():
#     print(f"Exchange {exchange}:")
#     for stat_name, value in stats.items():
#         print(f"  {stat_name}: {value}")

