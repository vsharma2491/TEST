# Squeeze Momentum Strategy

This repository contains a Pine Script v5 strategy for TradingView that is based on the Squeeze Momentum Indicator by LazyBear.

## How to Use

1.  **Open TradingView**: Log in to your TradingView account.
2.  **Open the Pine Editor**: Click on the "Pine Editor" tab at the bottom of the chart.
3.  **Copy the Code**: Open the `strategy.pine` file in this repository and copy the entire contents.
4.  **Paste into the Pine Editor**: Paste the copied code into the Pine Editor, replacing any default content.
5.  **Add to Chart**: Click the "Add to Chart" button. The strategy will be applied to your current chart.
6.  **View Backtest Results**: The "Strategy Tester" panel will open at the bottom, showing the backtest results, including performance summary, list of trades, and equity curve.

## Strategy Logic

The strategy is designed to enter and exit trades based on the Squeeze Momentum Indicator:

*   **Long Entry**: A long trade is entered when the momentum value crosses above the zero line and is colored lime or green.
*   **Short Entry**: A short trade is entered when the momentum value crosses below the zero line and is colored red or maroon.
*   **Exit**: A position is closed when the momentum crosses the zero line in the opposite direction.

You can adjust the indicator's parameters (BB Length, BB MultFactor, KC Length, KC MultFactor) in the strategy's settings to optimize its performance for different assets and timeframes.
