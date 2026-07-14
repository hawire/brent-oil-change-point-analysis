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
The repository now aligns more closely with the assignment brief:
- Real Brent price ingestion from Yahoo Finance (or a committed CSV if available).
- Exploratory data analysis and a report summarizing the observed time series behavior.
- A Bayesian change-point model implemented with PyMC and posterior summaries.
- A lightweight Flask dashboard exporting the EDA and Bayesian results through a simple web UI.
- Validation through pytest to confirm the repository structure, real-data workflow, and outputs.

Generated outputs are stored in the `outputs/` directory and the dashboard can be launched with `python src/react_app.py`.
