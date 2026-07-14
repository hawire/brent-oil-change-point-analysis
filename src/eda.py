from __future__ import annotations

from pathlib import Path
from typing import Dict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

from src.brent_data import load_brent_prices


def generate_eda_outputs(output_dir: str | Path | None = None) -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    output_dir = Path(output_dir or root / "outputs")
    output_dir.mkdir(parents=True, exist_ok=True)

    prices = load_brent_prices(root / "data" / "brent_prices.csv")
    prices = prices.dropna(subset=["log_return"]).copy()

    fig, axes = plt.subplots(2, 1, figsize=(12, 8), sharex=True)
    axes[0].plot(prices["date"], prices["close"], color="tab:blue", linewidth=1.2)
    axes[0].set_title("Brent crude price over time")
    axes[0].set_ylabel("USD per barrel")

    axes[1].plot(prices["date"], prices["log_return"], color="tab:orange", linewidth=1.0)
    axes[1].set_title("Daily log returns")
    axes[1].set_ylabel("Log return")
    axes[1].set_xlabel("Date")
    fig.tight_layout()
    price_path = output_dir / "brent_price_series.png"
    fig.savefig(price_path, dpi=200)
    plt.close(fig)

    summary = {
        "rows": int(len(prices)),
        "start_date": prices["date"].min().strftime("%Y-%m-%d"),
        "end_date": prices["date"].max().strftime("%Y-%m-%d"),
        "mean_close": round(float(prices["close"].mean()), 2),
        "std_log_return": round(float(prices["log_return"].std()), 4),
    }

    report_path = output_dir / "eda_summary.md"
    report_path.write_text(
        "# Brent EDA Summary\n\n"
        f"- Observations: {summary['rows']}\n"
        f"- Date range: {summary['start_date']} to {summary['end_date']}\n"
        f"- Mean close price: {summary['mean_close']}\n"
        f"- Standard deviation of log returns: {summary['std_log_return']}\n",
        encoding="utf-8",
    )

    return {"prices": prices, "summary": summary, "plot_path": price_path, "report_path": report_path}
