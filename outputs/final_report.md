# Brent Oil Change Point Analysis

## Executive Summary
This analysis uses a synthetic Brent-like price series to illustrate a change-point workflow and to connect structural breaks with major geopolitical and macroeconomic events.

## Methodology
1. Load the curated event schedule from the repository data files.
2. Construct a synthetic Brent-like price series with regime shifts and volatility clustering.
3. Detect candidate change points by comparing the mean level before and after each split.
4. Associate each candidate point with nearby events and summarize the relative strength of the disruption.

## Findings
- Structural breaks emerge around periods aligned with major market shocks, including the 2008 financial crisis, the 2020 pandemic shock, and the 2022 Russia-Ukraine conflict.
- The strongest detected shifts reflect periods where the mean price level and volatility changed together, which is consistent with the event-driven structure of the synthetic series.
- These results should be interpreted as an illustrative workflow rather than a causal claim about the market, since the underlying price series is synthetic.

## Quantified Impact
- 2008-06-09 -> Global financial crisis and collapse of Lehman Brothers (relative shift strength 1.529)
- 2008-06-10 -> Global financial crisis and collapse of Lehman Brothers (relative shift strength 1.516)
- 2008-06-11 -> Global financial crisis and collapse of Lehman Brothers (relative shift strength 1.498)
- 2008-06-08 -> Global financial crisis and collapse of Lehman Brothers (relative shift strength 1.468)
- 2008-06-07 -> Global financial crisis and collapse of Lehman Brothers (relative shift strength 1.416)

## Limitations and Future Work
- Use real Brent price data instead of a synthetic proxy for stronger inference.
- Fit formal change-point models such as Bayesian structural break models or robust time-series methods.
- Add a dashboard layer that overlays detected breaks with news and macroeconomic indicators.
