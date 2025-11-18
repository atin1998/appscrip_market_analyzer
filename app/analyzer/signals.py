

import pandas as pd
import numpy as np


def compute_indicators(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["sma_5"] = df["close"].rolling(5).mean()
    df["sma_20"] = df["close"].rolling(20).mean()
    df["ret"] = df["close"].pct_change()
    df["vol"] = df["ret"].rolling(20).std()
    return df


def generate_signal(df: pd.DataFrame):
    row = df.iloc[-1]

    if np.isnan(row["sma_5"]) or np.isnan(row["sma_20"]):
        return "NEUTRAL", 0.3, "Not enough data"

    if row["sma_5"] > row["sma_20"]:
        return (
            "BUY",
            0.6,
            "Short-term trend above long-term trend (SMA5 > SMA20)",
        )
    elif row["sma_5"] < row["sma_20"]:
        return (
            "SELL",
            0.6,
            "Short-term trend below long-term trend (SMA5 < SMA20)",
        )
    else:
        return "NEUTRAL", 0.4, "Moving averages are equal"
