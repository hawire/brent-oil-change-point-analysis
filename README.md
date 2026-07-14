# Brent Oil Change Point Analysis

## Project overview
This project lays the foundation for a change point analysis of Brent oil prices. It includes a structured workflow, an event dataset, assumptions and limitations, and a simple analysis notebook scaffold for future modeling work.

## Task 1 deliverables
- A documented workflow for analyzing Brent oil prices from ingestion to insight delivery.
- A structured event dataset with 15 major geopolitical and economic events relevant to oil markets.
- A summary of assumptions, limitations, and communication approaches for stakeholders.

## Repository structure
- `notebooks/` - analysis notebooks and exploratory work.
- `src/` - reusable Python modules.
- `scripts/` - utility scripts.
- `tests/` - testing suite.

## Setup
Install dependencies with:

```bash
pip install -r requirements.txt
```

For later Bayesian modeling work, optional PyMC and ArviZ dependencies are listed in the requirements file.

## Final submission notes
The repository now includes a complete analysis workflow package for the final submission:
- A reproducible Python analysis pipeline that generates figures, a report, and a simple dashboard.
- A curated event dataset of major oil-market shocks.
- Validation through pytest to confirm the repository structure and analysis outputs.

Generated outputs are stored in the `outputs/` directory and can be reviewed directly.
