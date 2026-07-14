from __future__ import annotations

from pathlib import Path
from typing import Optional

import numpy as np
import pandas as pd

try:
    import yfinance as yf
except Exception:  # pragma: no cover
    yf = None


def load_brent_prices(csv_path: Optional[str | Path] = None, force_download: bool = False) -> pd.DataFrame:
    """Load Brent crude price data from a committed CSV or download it from Yahoo Finance."""
    root = Path(__file__).resolve().parents[1]
    csv_path = Path(csv_path) if csv_path is not None else root / "data" / "brent_prices.csv"
    csv_path.parent.mkdir(parents=True, exist_ok=True)

    if force_download or not csv_path.exists():
        if yf is None:
            raise RuntimeError("yfinance is required to download Brent data")
        df = yf.download("BZ=F", start="2008-01-01", end="2026-07-14", progress=False, auto_adjust=False)
        if df.empty:
            raise RuntimeError("No Brent price data returned from Yahoo Finance")

        df = df.reset_index()
        if df.columns.nlevels > 1:
            df = df.copy()
            df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]

        date_col = "Date" if "Date" in df.columns else "Datetime"
        close_col = None
        for candidate in ["Close", "Adj Close", "AdjClose", "close"]:
            if candidate in df.columns:
                close_col = candidate
                break
        if close_col is None:
            raise RuntimeError("Unable to locate a price column in Yahoo Finance output")

        data = df[[date_col, close_col]].rename(columns={date_col: "date", close_col: "close"})
        data["date"] = pd.to_datetime(data["date"]).dt.normalize()
        data = data.dropna(subset=["close"]).sort_values("date").reset_index(drop=True)
        data.to_csv(csv_path, index=False)

    prices = pd.read_csv(csv_path)
    prices["date"] = pd.to_datetime(prices["date"])
    prices = prices.sort_values("date").reset_index(drop=True)
    prices["close"] = pd.to_numeric(prices["close"], errors="coerce")
    prices = prices.dropna(subset=["close"]).reset_index(drop=True)
    prices["log_price"] = np.log(prices["close"])
    prices["log_return"] = prices["log_price"].diff()
    return prices
