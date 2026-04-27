"""
Project configuration.

Change these values to test different stocks or parameters.
"""

TICKER = "RELIANCE.NS"
START_DATE = "2018-01-01"
END_DATE = None  # None means download until today

MOMENTUM_WINDOW = 60
VOLATILITY_WINDOW = 20
TRADING_DAYS = 252

TRANSACTION_COST = 0.001  # 0.10% per trade
RISK_FREE_RATE = 0.06     # 6% annual risk-free rate assumption
