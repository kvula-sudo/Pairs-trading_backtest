import os
import numpy as np


import numpy as np

START = "1995-01-01"
WINDOW = 60  # trading days 

ENTRY = 2.0  # open a trade when z is this
EXIT = 0.5   # close the trade when z is back here

COST = 0.0005  # cost each time the position changes (0.05%)


def clean(data):
    """Remove days where either price is missing."""
    return data.dropna()


def get_prices():
    """Download daily KO and PEP prices."""
    import yfinance as yf
    data = yf.download(["KO", "PEP"], start=START, auto_adjust=True)["Close"]
    return clean(data)


def add_zscore(prices):
    """Add the spread between KO and PEP, and its z-score."""
    df = prices.copy()
    df["spread"] = np.log(df["KO"]) - np.log(df["PEP"])
    mean = df["spread"].rolling(WINDOW).mean()
    std = df["spread"].rolling(WINDOW).std()
    df["z"] = (df["spread"] - mean) / std
    return df

def add_signals(df, entry=ENTRY, exit_=EXIT):
    """Add a 'position' column for the spread log(KO) - log(PEP).

    +1 = long KO and short PEP, -1 = short KO and long PEP, 0 = flat.
    This is the position we WANT after seeing today's close.
    Session 4 shifts it by one day to avoid look-ahead.
    """
    df = df.copy()
    positions = []
    pos = 0
    for z in df["z"]:
        if np.isnan(z):
            pos = 0                  # warm-up period, no z-score yet
        elif pos == 0:
            if z >= entry:
                pos = -1             # spread unusually high -> short it
            elif z <= -entry:
                pos = 1              # spread unusually low -> long it
        elif abs(z) <= exit_:
            pos = 0                  # spread back near normal -> close
        positions.append(pos)
    df["position"] = positions
    return df


def add_returns(df, cost=COST):
    """Add the strategy's daily return and its equity curve.

    The position is shifted one day: a position decided at today's close
    earns tomorrow's return. Without the shift we would be trading on
    information we didn't have yet (look-ahead).
    """
    df = df.copy()
    # change in the spread = KO log return minus PEP log return
    spread_return = df["spread"].diff().fillna(0)
    held = df["position"].shift(1).fillna(0)       # yesterday's decision
    trades = held.diff().abs().fillna(0)           # 1 when we open or close
    df["strategy_return"] = held * spread_return - cost * trades
    df["equity"] = np.exp(df["strategy_return"].cumsum())  # starts near 1.0
    return df


def plot_equity(df, path="results/equity_curve.png"):
    """Save the equity curve as a picture."""
    import matplotlib
    matplotlib.use("Agg")  # save to file, don't open a window
    import matplotlib.pyplot as plt
    os.makedirs(os.path.dirname(path), exist_ok=True)
    fig, ax = plt.subplots()
    ax.plot(df.index, df["equity"])
    ax.set_title("KO vs PEP pairs trading: equity curve")
    ax.set_ylabel("Value of 1 invested")
    fig.savefig(path)
    plt.close(fig)


def main():
    df = add_returns(add_signals(add_zscore(get_prices())))
    print(df["position"].value_counts())
    print(f"Total return: {df['equity'].iloc[-1] - 1:.1%}")
    plot_equity(df)
    print("Saved results/equity_curve.png")


if __name__ == "__main__":
    main()

