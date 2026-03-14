# Trader Behavior Insights

An exploratory data analysis project investigating the relationship between Bitcoin market sentiment and trader performance on Hyperliquid. This was completed as part of the Junior Data Scientist hiring process for Primetrade.ai.

## Project Overview

This assignment analyzes two primary datasets to uncover hidden patterns and deliver insights that can drive smarter trading strategies:
1. **Bitcoin Market Sentiment Dataset (Fear & Greed Index)**
2. **Historical Trader Data from Hyperliquid**

## Key Findings

Through data merging and statistical analysis, several intriguing correlations were discovered:

* **Profitability Driven by Greed**: Traders exhibited the highest Average Pnl ($67.89/trade) and optimal Win Rates (46.49%) during periods classified as **Extreme Greed**.
* **Volume Driven by Fear**: The highest total trading volume ($483M) and number of trades (61,837) occurred during periods of **Fear**, indicating heightened activity during market uncertainty.
* **Balanced Activity**: While absolute trade volume varied heavily by sentiment, the ratio between Buy and Sell volume within each sentiment category remained relatively balanced.

## Analysis Outputs

The comprehensive statistical breakdown and generated visualizations can be found in the `output/` directory:
- `summary_report.txt`: Extracted insights and aggregate tables.
- Various `.png` charts mapping trade frequency, volume, and PnL explicitly against the Fear & Greed Index.

## How to Run

1. Clone this repository.
2. The datasets `historical_data.csv` and `fear_greed_index.csv` should be placed in the root directory. *(Note: Datasets are excluded from this remote repository due to size limitations, please acquire them as outlined in the initial assignment).*
3. Create a virtual environment and install the dependencies:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install pandas matplotlib seaborn scipy
   ```
4. Run the analysis script:
   ```bash
   python3 trader_analysis.py
   ```
   *The script will process the data and output the findings directly into the `/output` folder.*
