import numpy as np

START = "1995-01-01"
WINDOW = 60  # trading days 

ENTRY = 2.0  # open a trade when z is this
EXIT = 0.5   # close the trade when z is back here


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


def main():
    df = add_signals(add_zscore(get_prices()))
    print(df.tail())
    print(df["position"].value_counts())


if __name__ == "__main__":
    main()

