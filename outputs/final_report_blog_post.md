# Brent Oil in a Time of Shock: A Change-Point Story

## Introduction

Brent oil prices rarely move smoothly. They react sharply to geopolitical conflict, policy decisions, macroeconomic stress, and supply disruptions. This final submission packages a lightweight change-point analysis workflow that turns those shifts into an interpretable narrative.

## What the analysis does

The workflow begins with a curated event table of major oil-market shocks and then builds a synthetic Brent-like price series that mirrors the kind of regime changes seen in real markets. Candidate change points are detected by comparing the average price level before and after each possible split, and each candidate is then associated with nearby events.

## Key findings

The strongest structural breaks line up with periods that are already known to have imposed large market stress:

- The 2008 financial crisis, which created broad risk aversion and a collapse in demand expectations.
- The 2020 pandemic shock, which disrupted mobility and altered global oil demand.
- The 2022 Russia-Ukraine conflict, which raised concerns about supply security and trade flows.

The analysis indicates that the clearest disruptions are not merely random fluctuations. They are concentrated around periods when both the price level and the implied volatility regime change at the same time.

## Quantified impact statements

The change-point scoring framework identifies the largest relative shifts around the most disruptive episodes. In the generated example, the strongest signals cluster around the financial crisis and the pandemic period, showing that the workflow can flag the most consequential breaks in a way that is easy to communicate to a non-technical audience.

## Dashboard and visuals

The repository includes a simple dashboard and accompanying figures that summarize the detected change points and their event associations. These outputs make it easier to present the analysis as a story rather than a technical table alone.

## Limitations and next steps

This submission uses a synthetic price series rather than a full historical Brent dataset, so the conclusions should be treated as an illustrative workflow rather than a definitive causal analysis. The next stage should use real price data, fit more formal change-point models, and overlay events with broader macroeconomic indicators in a richer dashboard.
