# Brent Oil Price Change Point Analysis Plan

## 1. Analysis workflow
1. Data ingestion: load Brent oil price data and standardize date formats.
2. Data cleaning: remove missing values, sort chronologically, and validate price ranges.
3. Exploratory analysis: inspect trends, volatility, and stationarity using rolling statistics and statistical tests.
4. Event compilation: assemble a structured table of geopolitical, OPEC, and macroeconomic events with approximate dates.
5. Change point modeling: fit statistical models to identify structural breaks in mean and volatility.
6. Interpretation: connect detected structural breaks to known events and assess plausibility.
7. Reporting: summarize findings in written analysis, charts, and stakeholder-ready slides.

## 2. Event data collection
The event dataset should include major shocks such as the 2008 financial crisis, the Arab Spring, the pandemic shock of 2020, and OPEC production decisions.

## 3. Assumptions and limitations
- The analysis assumes that price changes can be partially explained by observable events, but not fully determined by them.
- Statistical change points indicate structural breaks in the observed series, not proof of causality.
- Event dates are approximate and may not perfectly align with market responses.
- The analysis is based on daily prices and may miss intraday reactions or lagged effects.

## 4. Communication channels
- Executive summary report for policymakers and investors.
- Slide deck with event timelines and model outputs.
- Technical appendix with code, diagnostics, and model assumptions.
