"""
Backtesting module.

This file calculates strategy returns while avoiding look-ahead bias.
"""

import pandas as pd


def run_backtest(data: pd.DataFrame, transaction_cost: float) -> pd.DataFrame:
    """
    Run backtest.

    Important:
    We use yesterday's signal for today's return.
    This avoids look-ahead bias.

    Parameters
    ----------
    data : pd.DataFrame
        DataFrame with log_return and signal columns.
    transaction_cost : float
        Cost paid when position changes.

    Returns
    -------
    pd.DataFrame
        DataFrame with strategy returns and equity curves.
    """
    df = data.copy()

    # Use previous day's signal.
    df["position"] = df["signal"].shift(1).fillna(0)

    # Trade happens when position changes.
    df["trade"] = df["position"].diff().abs().fillna(0)

    # Strategy return = position * asset return - cost when trading
    df["strategy_return"] = (
        df["position"] * df["log_return"]
        - df["trade"] * transaction_cost
    )

    df["buy_hold_equity"] = (1 + df["log_return"]).cumprod()
    df["strategy_equity"] = (1 + df["strategy_return"]).cumprod()

    return df
