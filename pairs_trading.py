import numpy as np

START = "1995-01-01"
WINDOW = 60  # trading days used to decide what is "normal"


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


def main():
    df = add_zscore(get_prices())
    print(df.tail())


if __name__ == "__main__":
    main()