from data_fetcher import fetch_stock
from analyzer import add_moving_average, print_summary
from visualization import plot_stock

print("Stock Price Analyzer")

symbol = input("Enter stock symbol (example: AAPL): ")

data = fetch_stock(symbol)

data = add_moving_average(data)

print_summary(data)

plot_stock(data, symbol)