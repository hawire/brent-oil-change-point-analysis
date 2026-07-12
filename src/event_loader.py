from pathlib import Path
import pandas as pd


def load_major_events(csv_path: str | None = None) -> pd.DataFrame:
    """Load the structured event dataset used for the analysis workflow."""
    if csv_path is None:
        root = Path(__file__).resolve().parents[1]
        csv_path = root / "data" / "major_events.csv"
    events = pd.read_csv(csv_path)
    events["date"] = pd.to_datetime(events["date"])
    return events.sort_values("date").reset_index(drop=True)
