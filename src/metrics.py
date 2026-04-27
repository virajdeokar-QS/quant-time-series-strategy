"""
Performance metrics module.

This file measures whether the strategy performed well.
"""

import numpy as np
import pandas as pd


def calculate_cagr(equity_curve: pd.Series, trading_days: int) -> float:
    """
    CAGR = Compound Annual Growth Rate.
    It tells us average yearly growth.
    """
    total_return = equity_curve.iloc[-1] / equity_curve.iloc[0]
    years = len(equity_curve) / trading_days
    return total_return ** (1 / years) - 1


def calculate_max_drawdown(equity_curve: pd.Series) -> float:
    """
    Maximum drawdown tells us the worst fall from peak to bottom.
    """
    running_max = equity_curve.cummax()
    drawdown = equity_curve / running_max - 1
    return drawdown.min()


def calculate_sharpe_ratio(
    returns: pd.Series,
    risk_free_rate: float,
    trading_days: int
) -> float:
    """
    Sharpe ratio tells us return per unit of risk.

    Higher is generally better.
    """
    daily_rf = risk_free_rate / trading_days
    excess_returns = returns - daily_rf

    if excess_returns.std() == 0:
        return 0.0

    return np.sqrt(trading_days) * excess_returns.mean() / excess_returns.std()


def calculate_hit_ratio(returns: pd.Series) -> float:
    """
    Hit ratio = percentage of days strategy made money.
    """
    active_returns = returns[returns != 0]

    if len(active_returns) == 0:
        return 0.0

    return (active_returns > 0).mean()


def performance_summary(
    data: pd.DataFrame,
    trading_days: int,
    risk_free_rate: float
) -> dict:
    """
    Create performance summary dictionary.
    """
    strategy_returns = data["strategy_return"].dropna()
    buy_hold_returns = data["log_return"].dropna()

    summary = {
        "Strategy CAGR": calculate_cagr(data["strategy_equity"], trading_days),
        "Buy & Hold CAGR": calculate_cagr(data["buy_hold_equity"], trading_days),
        "Strategy Volatility": strategy_returns.std() * np.sqrt(trading_days),
        "Buy & Hold Volatility": buy_hold_returns.std() * np.sqrt(trading_days),
        "Strategy Sharpe": calculate_sharpe_ratio(strategy_returns, risk_free_rate, trading_days),
        "Buy & Hold Sharpe": calculate_sharpe_ratio(buy_hold_returns, risk_free_rate, trading_days),
        "Strategy Max Drawdown": calculate_max_drawdown(data["strategy_equity"]),
        "Buy & Hold Max Drawdown": calculate_max_drawdown(data["buy_hold_equity"]),
        "Strategy Hit Ratio": calculate_hit_ratio(strategy_returns),
        "Total Trades": int(data["trade"].sum())
    }

    return summary
