from pathlib import Path


def test_required_files_exist():
    root = Path(__file__).resolve().parents[1]
    required_paths = [
        root / "README.md",
        root / "requirements.txt",
        root / "docs" / "analysis_workflow.md",
        root / "data" / "major_events.csv",
    ]
    for path in required_paths:
        assert path.exists(), f"Missing required file: {path}"
