from pathlib import Path

from src.brent_data import load_brent_prices
from src.eda import generate_eda_outputs


def test_real_brent_data_pipeline(tmp_path):
    root = Path(__file__).resolve().parents[1]
    prices = load_brent_prices(root / "data" / "brent_prices.csv")

    assert len(prices) > 100
    assert "log_return" in prices.columns

    eda = generate_eda_outputs(tmp_path)
    assert eda["summary"]["rows"] > 100
    assert eda["plot_path"].exists()
    assert eda["report_path"].exists()
