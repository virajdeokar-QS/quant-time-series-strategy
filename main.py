"""
Main project runner.

Run this file from terminal:

python main.py
"""

import pandas as pd

from src.config import (
    TICKER,
    START_DATE,
    END_DATE,
    MOMENTUM_WINDOW,
    VOLATILITY_WINDOW,
    TRADING_DAYS,
    TRANSACTION_COST,
    RISK_FREE_RATE
)
from src.data_loader import download_price_data
from src.features import add_time_series_features
from src.strategy import build_signal
from src.backtest import run_backtest
from src.metrics import performance_summary
from src.plot_results import plot_equity_curve, plot_signal


def main():
    raw_path = f"data/raw/{TICKER}_prices.csv"
    processed_path = f"data/processed/{TICKER}_strategy_data.csv"

    print(f"Downloading data for {TICKER}...")
    data = download_price_data(TICKER, START_DATE, END_DATE, raw_path)

    print("Creating time-series features...")
    data = add_time_series_features(
        data=data,
        momentum_window=MOMENTUM_WINDOW,
        volatility_window=VOLATILITY_WINDOW,
        trading_days=TRADING_DAYS
    )

    print("Building trading signal...")
    data = build_signal(data)

    print("Running backtest...")
    data = run_backtest(data, transaction_cost=TRANSACTION_COST)

    print("Calculating performance...")
    summary = performance_summary(
        data=data,
        trading_days=TRADING_DAYS,
        risk_free_rate=RISK_FREE_RATE
    )

    data.to_csv(processed_path, index=False)

    plot_equity_curve(data, "reports/figures/equity_curve.png")
    plot_signal(data, "reports/figures/signals.png")

    print("\n===== PERFORMANCE SUMMARY =====")
    for key, value in summary.items():
        if isinstance(value, float):
            print(f"{key}: {value:.2%}")
        else:
            print(f"{key}: {value}")

    print("\nFiles created:")
    print(f"- {raw_path}")
    print(f"- {processed_path}")
    print("- reports/figures/equity_curve.png")
    print("- reports/figures/signals.png")


if __name__ == "__main__":
    main()
