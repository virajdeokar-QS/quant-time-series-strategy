"""
Basic tests for performance metrics.

Run:
pytest
"""

import pandas as pd
from src.metrics import calculate_max_drawdown, calculate_hit_ratio


def test_max_drawdown():
    equity = pd.Series([1.0, 1.2, 1.1, 1.5, 1.0])
    result = calculate_max_drawdown(equity)
    assert round(result, 2) == -0.33


def test_hit_ratio():
    returns = pd.Series([0.01, -0.02, 0.03, 0.00])
    result = calculate_hit_ratio(returns)
    assert round(result, 2) == 0.67
