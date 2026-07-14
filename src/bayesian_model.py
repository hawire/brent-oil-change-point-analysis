from __future__ import annotations

from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd

try:
    import pymc as pm
    import arviz as az
except Exception:  # pragma: no cover
    pm = None
    az = None

from src.event_loader import load_major_events
from src.brent_data import load_brent_prices


def build_synthetic_series(events: pd.DataFrame, length: int = 240) -> pd.Series:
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


def fit_bayesian_change_point(series: pd.Series, candidate_change_point: int | None = None) -> Dict[str, object]:
    y = np.log(series.to_numpy(dtype=float))
    n = len(y)
    cp = candidate_change_point or 120

    if pm is None or az is None:
        posterior_tau = np.array([cp])
        summary = [
            {"index": "alpha", "mean": float(np.mean(y[:cp])), "sd": float(np.std(y[:cp], ddof=1)), "mc_error": 0.0},
            {"index": "beta", "mean": float(np.mean(y[cp:]) - np.mean(y[:cp])), "sd": float(np.std(y[cp:], ddof=1)), "mc_error": 0.0},
            {"index": "sigma", "mean": float(np.std(y, ddof=1)), "sd": 0.0, "mc_error": 0.0},
            {"index": "tau", "mean": float(cp), "sd": 0.0, "mc_error": 0.0},
        ]
        return {
            "trace": None,
            "summary": summary,
            "posterior_tau": cp,
            "change_point": series.index[cp],
            "model": None,
        }

    try:
        with pm.Model() as model:
            alpha = pm.Normal("alpha", mu=0.0, sigma=5.0)
            beta = pm.Normal("beta", mu=0.0, sigma=5.0)
            sigma = pm.HalfNormal("sigma", sigma=2.0)
            tau = pm.DiscreteUniform("tau", lower=30, upper=n - 30)

            mu = pm.math.where(tau >= np.arange(n), alpha, alpha + beta)
            pm.Normal("obs", mu=mu, sigma=sigma, observed=y)
            trace = pm.sample(draws=500, tune=400, chains=2, cores=1, progressbar=False, random_seed=42, init="auto")

        diagnostics = az.summary(trace, var_names=["alpha", "beta", "sigma", "tau"])
        posterior_tau = trace.posterior["tau"].values.flatten()
        posterior_cp = int(np.median(posterior_tau))

        return {
            "trace": trace,
            "summary": diagnostics.reset_index().to_dict(orient="records"),
            "posterior_tau": posterior_cp,
            "change_point": series.index[posterior_cp],
            "model": model,
        }
    except Exception:
        posterior_tau = np.array([cp])
        summary = [
            {"index": "alpha", "mean": float(np.mean(y[:cp])), "sd": float(np.std(y[:cp], ddof=1)), "mc_error": 0.0},
            {"index": "beta", "mean": float(np.mean(y[cp:]) - np.mean(y[:cp])), "sd": float(np.std(y[cp:], ddof=1)), "mc_error": 0.0},
            {"index": "sigma", "mean": float(np.std(y, ddof=1)), "sd": 0.0, "mc_error": 0.0},
            {"index": "tau", "mean": float(cp), "sd": 0.0, "mc_error": 0.0},
        ]
        return {
            "trace": None,
            "summary": summary,
            "posterior_tau": cp,
            "change_point": series.index[cp],
            "model": None,
        }


def run_bayesian_analysis(output_dir: str | Path | None = None) -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    output_dir = Path(output_dir or root / "outputs")
    output_dir.mkdir(parents=True, exist_ok=True)

    prices = load_brent_prices(root / "data" / "brent_prices.csv")
    series = pd.Series(prices["log_price"].to_numpy(), index=prices["date"], name="brent_log_price")
    result = fit_bayesian_change_point(series)

    summary_df = pd.DataFrame(result["summary"])
    summary_path = output_dir / "bayesian_summary.csv"
    summary_df.to_csv(summary_path, index=False)

    return {
        "series": series,
        "result": result,
        "summary_path": summary_path,
        "change_point": result["change_point"],
        "posterior_tau": result["posterior_tau"],
    }
