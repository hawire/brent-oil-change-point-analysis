from pathlib import Path

from src.event_loader import load_major_events


def test_event_loader_reads_expected_rows():
    root = Path(__file__).resolve().parents[1]
    events = load_major_events(root / "data" / "major_events.csv")

    assert len(events) >= 10
    assert "event_description" in events.columns
    assert events.iloc[0]["date"].year >= 2008
