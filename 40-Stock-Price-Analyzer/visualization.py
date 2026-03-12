import matplotlib.pyplot as plt

def plot_stock(data, symbol):

    plt.figure()

    plt.plot(data["Close"], label="Close Price")
    plt.plot(data["MA20"], label="MA20")
    plt.plot(data["MA50"], label="MA50")

    plt.title(symbol + " Stock Price")
    plt.xlabel("Date")
    plt.ylabel("Price")

    plt.legend()

    plt.show()