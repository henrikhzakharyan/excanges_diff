import numpy as np


def abs_similarity(base_exchange, comparison_exchanges = []):
    abs_similarity = {}
    for i, exchange in enumerate(comparison_exchanges):
        diff = (exchange["Close"] - base_exchange["Close"]).abs()
        abs_similarity[i] = {
            "mean_abs_diff": diff.mean(),
            "max_abs_diff": diff.max(),
            "mean_pct_diff": (diff / base_exchange["Close"]).mean() * 100,
            "max_pct_diff": (diff / base_exchange["Close"]).max() * 100,
        }
        
    for exchange, stats in abs_similarity.items():
        print(f"\nExchange {exchange}:")
        for stat_name, value in stats.items():
            print(f"  {stat_name}: {value}")