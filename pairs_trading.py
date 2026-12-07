START = "1995-01-01"


def clean(data):
    """Remove days where either price is missing."""
    return data.dropna()


def get_prices():
    """Download daily KO and PEP prices."""
    import yfinance as yf
    data = yf.download(["KO", "PEP"], start=START, auto_adjust=True)["Close"]
    return clean(data)


def main():
    prices = get_prices()
    print(prices.head())
    print(prices.tail())


if __name__ == "__main__":
    main()