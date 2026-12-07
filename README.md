# Pairs Trading Backtest: Coca-Cola vs PepsiCo

## Summary
This project is a Python program that tests whether a simple pairs trading strategy on Coca-Cola (KO) and PepsiCo (PEP) would have made money over a long period. It downloads historical prices, finds when the gap between the two stocks is unusually large, simulates trades with estimated costs, and shows the results as numbers and charts. The goal is to learn and to evaluate the strategy honestly, not to trade real money.

## Requirements
- The program should download daily KO and PEP prices from 1995 onwards.
- It should calculate the spread between the stocks and its rolling z-score.
- It should open and close trades based on z-score thresholds.
- It should only act on a signal from the following day, to avoid using future data.
- It should include trading and borrowing costs.
- It should report yearly return, Sharpe ratio and worst drop, in total and per 5-year period.
- It should compare the strategy with buying and holding both stocks.
- It should plot the spread, z-score and value over time.

## If there is time
- Test other stock pairs.
- Add a stop-loss.
- Choose settings on older data and evaluate them on newer data.
- Add a cointegration test.

## Timeline
- Week of 7 December: set up the repo, first backtest, Makefile and tests.
- Week of 10 December: check results, improve tests, compare settings.
- Following weeks: optional features, reflections and demo preparation.
