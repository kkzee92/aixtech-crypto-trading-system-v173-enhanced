"""Synthetic market data generator for paper mode (enhanced v173)."""
import pandas as pd
import numpy as np

def generate_synthetic_candles(n: int = 250, asset_class: str = "major") -> pd.DataFrame:
    np.random.seed(42 if asset_class == "major" else abs(hash(asset_class)) % 10000)
    base_price = 60000 if "btc" in asset_class.lower() or asset_class == "major" else 3000
    if asset_class == "stable":
        base_price = 1.0
        vol = 0.001
    elif asset_class in ("high_vol", "small_alt", "meme"):
        vol = 0.095
    elif asset_class == "perp":
        vol = 0.048
    else:
        vol = 0.032
    returns = np.random.normal(0.0002, vol, n)
    prices = base_price * np.cumprod(1 + returns)
    high = prices * (1 + np.abs(np.random.normal(0, vol/2, n)))
    low = prices * (1 - np.abs(np.random.normal(0, vol/2, n)))
    # Ensure OHLC consistency
    high = np.maximum(high, prices)
    low = np.minimum(low, prices)
    volume = np.random.lognormal(10, 1.3, n)
    df = pd.DataFrame({
        "open": prices * 0.999,
        "high": high,
        "low": low,
        "close": prices,
        "volume": volume
    })
    return df
