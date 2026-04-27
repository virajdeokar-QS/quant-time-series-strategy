"""
Trading strategy module.

This file converts features into buy/sell signals.
"""

import pandas as pd


def build_signal(data: pd.DataFrame) -> pd.DataFrame:
    """
    Build time-series momentum signal with volatility filter.

    Buy condition:
    - momentum > 0
    - rolling volatility is below its median

    Signal:
    - 1 means invested
    - 0 means cash

    Returns
    -------
    pd.DataFrame
        DataFrame with signal column.
    """
    df = data.copy()

    volatility_threshold = df["rolling_volatility"].median()

    df["signal"] = 0
    df.loc[
        (df["momentum"] > 0) &
        (df["rolling_volatility"] < volatility_threshold),
        "signal"
    ] = 1

    return df
