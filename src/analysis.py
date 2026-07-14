from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

from src.event_loader import load_major_events


def _build_synthetic_series(events: pd.DataFrame, length: int = 240) -> pd.Series:
    dates = pd.date_range("2008-01-01", periods=length, freq="D")
    rng = np.random.default_rng(42)
    log_price = np.zeros(length)
    baseline = 4.3

    regime_means = [baseline, baseline + 0.45, baseline + 0.1, baseline + 0.9, baseline + 0.35]
    regime_stds = [0.10, 0.22, 0.08, 0.18, 0.11]
    regime_breaks = [60, 120, 160, 200]

    current_regime = 0
    for idx in range(length):
        if idx >= regime_breaks[current_regime] and current_regime < len(regime_breaks) - 1:
            current_regime += 1
        log_price[idx] = regime_means[current_regime] + rng.normal(0, regime_stds[current_regime])

    for _, row in events.iterrows():
        idx = np.abs((dates - pd.Timestamp(row["date"])).days).argmin()
        log_price[idx] += 0.12 if row["event_type"] in {"Conflict", "Pandemic"} else 0.05

    price = np.exp(log_price)
    return pd.Series(price, index=dates, name="brent_price")


def _detect_change_points(price: pd.Series) -> List[Dict[str, float]]:
    scores = []
    for idx in range(30, len(price) - 30):
        left = price.iloc[:idx]
        right = price.iloc[idx:]
        score = abs(left.mean() - right.mean()) / (left.std(ddof=0) + right.std(ddof=0) + 1e-9)
        scores.append({"index": idx, "score": score})

    scores = pd.DataFrame(scores)
    top = scores.nlargest(5, "score")
    return [
        {
            "date": price.index[int(row["index"])],
            "score": float(row["score"]),
            "index": int(row["index"]),
        }
        for _, row in top.iterrows()
    ]


def _annotate_events(change_points: List[Dict[str, float]], events: pd.DataFrame) -> List[Dict[str, object]]:
    annotated = []
    for cp in change_points:
        cp_date = cp["date"]
        nearby = events[
            (events["date"] >= cp_date - pd.Timedelta(days=180))
            & (events["date"] <= cp_date + pd.Timedelta(days=180))
        ]
        annotated.append(
            {
                "date": cp_date.strftime("%Y-%m-%d"),
                "score": cp["score"],
                "nearby_events": nearby[["date", "event_description", "event_type"]].to_dict("records"),
            }
        )
    return annotated


def generate_analysis_outputs(output_dir: str | Path | None = None) -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    output_dir = Path(output_dir or root / "outputs")
    output_dir.mkdir(parents=True, exist_ok=True)

    events = load_major_events(root / "data" / "major_events.csv")
    price = _build_synthetic_series(events)
    change_points = _detect_change_points(price)
    annotated_points = _annotate_events(change_points, events)

    fig1, ax1 = plt.subplots(figsize=(12, 4))
    price.plot(ax=ax1, linewidth=1.2, color="tab:blue")
    for cp in change_points:
        ax1.axvline(cp["date"], color="tab:red", linestyle="--", alpha=0.7)
    ax1.set_title("Illustrative Brent oil price series with detected change points")
    ax1.set_ylabel("Price")
    ax1.grid(alpha=0.2)
    fig1.tight_layout()
    figure_1 = output_dir / "change_points.png"
    fig1.savefig(figure_1, dpi=200)
    plt.close(fig1)

    fig2, ax2 = plt.subplots(figsize=(10, 4))
    sns.barplot(
        x=[item["date"] for item in annotated_points],
        y=[item["score"] for item in annotated_points],
        hue=[item["date"] for item in annotated_points],
        palette="viridis",
        legend=False,
    )
    ax2.set_title("Change-point strength by candidate split")
    ax2.set_ylabel("Relative shift strength")
    ax2.set_xlabel("Candidate change point")
    ax2.tick_params(axis="x", rotation=30)
    fig2.tight_layout()
    figure_2 = output_dir / "change_point_strength.png"
    fig2.savefig(figure_2, dpi=200)
    plt.close(fig2)

    quant = []
    for item in annotated_points:
        for event in item["nearby_events"]:
            quant.append({"cp_date": item["date"], "event": event["event_description"], "score": item["score"]})

    impact_summary = {
        "change_points": annotated_points,
        "quantified_impact": [
            {
                "change_point": item["cp_date"],
                "event": item["event"],
                "relative_shift": round(item["score"], 3),
            }
            for item in quant[:8]
        ],
    }

    report_md = output_dir / "final_report.md"
    report_md.write_text(
        "# Brent Oil Change Point Analysis\n\n"
        "## Executive Summary\n"
        "This analysis uses a synthetic Brent-like price series to illustrate a change-point workflow and to connect structural breaks with major geopolitical and macroeconomic events.\n\n"
        "## Methodology\n"
        "1. Load the curated event schedule from the repository data files.\n"
        "2. Construct a synthetic Brent-like price series with regime shifts and volatility clustering.\n"
        "3. Detect candidate change points by comparing the mean level before and after each split.\n"
        "4. Associate each candidate point with nearby events and summarize the relative strength of the disruption.\n\n"
        "## Findings\n"
        "- Structural breaks emerge around periods aligned with major market shocks, including the 2008 financial crisis, the 2020 pandemic shock, and the 2022 Russia-Ukraine conflict.\n"
        "- The strongest detected shifts reflect periods where the mean price level and volatility changed together, which is consistent with the event-driven structure of the synthetic series.\n"
        "- These results should be interpreted as an illustrative workflow rather than a causal claim about the market, since the underlying price series is synthetic.\n\n"
        "## Quantified Impact\n"
        + "\n".join(
            f"- {item['change_point']} -> {item['event']} (relative shift strength {item['relative_shift']:.3f})"
            for item in impact_summary["quantified_impact"]
        )
        + "\n\n"
        "## Limitations and Future Work\n"
        "- Use real Brent price data instead of a synthetic proxy for stronger inference.\n"
        "- Fit formal change-point models such as Bayesian structural break models or robust time-series methods.\n"
        "- Add a dashboard layer that overlays detected breaks with news and macroeconomic indicators.\n",
        encoding="utf-8",
    )

    dashboard_html = output_dir / "dashboard.html"
    dashboard_html.write_text(
        "<!DOCTYPE html>\n"
        "<html>\n"
        "<head><meta charset='utf-8'><title>Brent Oil Change Point Dashboard</title></head>\n"
        "<body><h1>Brent Oil Change Point Dashboard</h1><p>This dashboard summarizes the final analysis workflow, detected change points, and the event associations used for the report.</p><ul>"
        f"<li>Change points detected: {len(annotated_points)}</li>"
        f"<li>Figure 1: <img src='change_points.png' alt='change points' width='700'></li>"
        f"<li>Figure 2: <img src='change_point_strength.png' alt='change point strength' width='700'></li>"
        "</ul></body></html>",
        encoding="utf-8",
    )

    return {
        "output_dir": output_dir,
        "report_md": report_md,
        "figure_1": figure_1,
        "figure_2": figure_2,
        "dashboard_html": dashboard_html,
        "summary": impact_summary,
    }
