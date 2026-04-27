"""
Data loader module.

This file downloads market price data using yfinance.
"""

from pathlib import Path
import pandas as pd
import yfinance as yf


def download_price_data(ticker: str, start_date: str, end_date: str | None, save_path: str) -> pd.DataFrame:
    """
    Download adjusted close price data from Yahoo Finance.

    Parameters
    ----------
    ticker : str
        Stock ticker, e.g. "RELIANCE.NS"
    start_date : str
        Start date in YYYY-MM-DD format
    end_date : str | None
        End date in YYYY-MM-DD format. If None, downloads latest available data.
    save_path : str
        CSV path where raw data will be saved

    Returns
    -------
    pd.DataFrame
        DataFrame with Date and Adj Close columns
    """
    data = yf.download(ticker, start=start_date, end=end_date, auto_adjust=False, progress=False)

    if data.empty:
        raise ValueError(f"No data downloaded for ticker: {ticker}")

    data = data.reset_index()

    if "Adj Close" not in data.columns:
        raise ValueError("Adjusted Close column not found in downloaded data.")

    clean = data[["Date", "Adj Close"]].copy()
    clean.columns = ["date", "adj_close"]

    Path(save_path).parent.mkdir(parents=True, exist_ok=True)
    clean.to_csv(save_path, index=False)

    return clean


def load_price_data(path: str) -> pd.DataFrame:
    """
    Load price data from CSV.
    """
    data = pd.read_csv(path)
    data["date"] = pd.to_datetime(data["date"])
    return data
