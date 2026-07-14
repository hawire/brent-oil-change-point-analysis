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
The repository now includes a fuller submission aligned with the assignment brief:
- A reproducible Python analysis pipeline that generates figures and reports.
- A Bayesian change-point model implemented with PyMC, including posterior summaries and MCMC diagnostics.
- A lightweight Flask dashboard exposing the Bayesian results through a simple web interface.
- Validation through pytest to confirm the repository structure, modeling workflow, and outputs.

Generated outputs are stored in the `outputs/` directory and the dashboard can be launched with `python app.py`.
