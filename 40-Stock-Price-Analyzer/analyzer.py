def add_moving_average(data):

    data["MA20"] = data["Close"].rolling(window=20).mean()
    data["MA50"] = data["Close"].rolling(window=50).mean()

    return data


def print_summary(data):

    print("\nStock Summary")
    print("----------------")

    print("Latest Price:", round(data["Close"].iloc[-1],2))
    print("Highest Price:", round(data["High"].max(),2))
    print("Lowest Price:", round(data["Low"].min(),2))