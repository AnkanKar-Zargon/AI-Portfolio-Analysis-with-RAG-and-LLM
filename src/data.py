import yfinance as yf

def get_stock_data(symbol):
    df = yf.download(symbol, period="1mo", interval="1d", progress=False)
    df.reset_index(inplace=True)
    return df