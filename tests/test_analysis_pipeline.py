from pathlib import Path

from src.analysis import generate_analysis_outputs


def test_generate_analysis_outputs_creates_expected_files(tmp_path):
    outputs = generate_analysis_outputs(tmp_path)

    assert outputs["report_md"].exists()
    assert outputs["figure_1"].exists()
    assert outputs["figure_2"].exists()
    assert outputs["dashboard_html"].exists()
    assert len(outputs["summary"]["change_points"]) >= 3
    assert outputs["summary"]["quantified_impact"]
