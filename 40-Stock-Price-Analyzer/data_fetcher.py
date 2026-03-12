import yfinance as yf

def fetch_stock(symbol):

    stock = yf.download(symbol, period="6mo")

    return stock