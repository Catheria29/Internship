import yfinance as yf
import time

class StockService:

    def get_stock_data(self, ticker: str, period="6mo"):
        # start_fetch = time.time()
        data = yf.download(ticker, period=period)
        # print(f"yfinance download took: {(time.time() - start_fetch) * 1000:.2f} ms")
        # start_format = time.time()

        

        if data.empty:
            raise ValueError("Invalid ticker")

        # Remove MultiIndex columns from yfinance
        data.columns = data.columns.get_level_values(0)

        data = data.reset_index()
        data = data[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
        # print(f"pandas formatting took: {(time.time() - start_format) * 1000:.2f} ms")

        return data