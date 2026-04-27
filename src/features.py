"""
Feature engineering module.

This file creates returns, momentum, and volatility features.
"""

import numpy as np
import pandas as pd


def add_time_series_features(
    data: pd.DataFrame,
    momentum_window: int,
    volatility_window: int,
    trading_days: int
) -> pd.DataFrame:
    """
    Add core quantitative time-series features.

    Features:
    - simple_return
    - log_return
    - momentum
    - rolling_volatility

    Parameters
    ----------
    data : pd.DataFrame
        Must contain date and adj_close columns.
    momentum_window : int
        Lookback window for momentum.
    volatility_window : int
        Lookback window for volatility.
    trading_days : int
        Number of trading days in a year.

    Returns
    -------
    pd.DataFrame
        DataFrame with features.
    """
    df = data.copy()
    df = df.sort_values("date")

    df["simple_return"] = df["adj_close"].pct_change()

    # Log return is commonly used in quant finance because it behaves better mathematically.
    df["log_return"] = np.log(df["adj_close"] / df["adj_close"].shift(1))

    # Momentum says: how much has price changed over last N days?
    df["momentum"] = df["adj_close"] / df["adj_close"].shift(momentum_window) - 1

    # Rolling volatility says: how bumpy/wild were returns recently?
    df["rolling_volatility"] = (
        df["log_return"]
        .rolling(volatility_window)
        .std()
        * np.sqrt(trading_days)
    )

    return df.dropna().reset_index(drop=True)
