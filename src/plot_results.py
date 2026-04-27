"""
Plotting module.

This file creates clean charts for GitHub README and reports.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd


def plot_equity_curve(data: pd.DataFrame, save_path: str) -> None:
    """
    Plot strategy vs buy-and-hold equity curve.
    """
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 6))
    plt.plot(data["date"], data["strategy_equity"], label="Strategy")
    plt.plot(data["date"], data["buy_hold_equity"], label="Buy & Hold")
    plt.title("Strategy vs Buy & Hold")
    plt.xlabel("Date")
    plt.ylabel("Growth of ₹1")
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()


def plot_signal(data: pd.DataFrame, save_path: str) -> None:
    """
    Plot price with buy signal overlay.
    """
    Path(save_path).parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(12, 6))
    plt.plot(data["date"], data["adj_close"], label="Adjusted Close")
    plt.scatter(
        data.loc[data["signal"] == 1, "date"],
        data.loc[data["signal"] == 1, "adj_close"],
        marker="^",
        label="Signal = Invested"
    )
    plt.title("Price with Strategy Signal")
    plt.xlabel("Date")
    plt.ylabel("Adjusted Close")
    plt.legend()
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
