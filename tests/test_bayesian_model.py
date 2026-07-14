from pathlib import Path

from src.bayesian_model import build_synthetic_series, run_bayesian_analysis
from src.event_loader import load_major_events


def test_bayesian_analysis_reports_change_point(tmp_path):
    root = Path(__file__).resolve().parents[1]
    events = load_major_events(root / "data" / "major_events.csv")
    series = build_synthetic_series(events)

    assert len(series) > 100
    assert series.name == "brent_price"

    output = run_bayesian_analysis(tmp_path)
    assert output["summary_path"].exists()
    assert output["posterior_tau"] >= 30
    assert output["change_point"] is not None
