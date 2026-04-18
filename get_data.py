import yfinance as yf
import pandas as pd
import sqlite3
from datetime import datetime, timedelta

TICKERS = ['MSFT', 'NVDA', 'AAPL']
END_DATE = datetime.today().strftime('%Y-%m-%d')
START_DATE = (datetime.today() - timedelta(days=3*365)).strftime('%Y-%m-%d')
DB_PATH = 'stocks.db'

def fetch_and_store():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS stock_prices (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            ticker TEXT,
            date TEXT,
            open REAL,
            high REAL,
            low REAL,
            close REAL,
            volume INTEGER
        )
    """)

    conn.commit()

    for ticker in TICKERS:
        print(f"Fetching {ticker}...")
        df = yf.download(ticker, start=START_DATE, end=END_DATE)
    
        # Flatten MultiIndex columns if present
        df.columns = [col[0] if isinstance(col, tuple) else col for col in df.columns]
    
        df.reset_index(inplace=True)
        df['ticker'] = ticker

        cursor.execute("DELETE FROM stock_prices WHERE ticker = ?", (ticker,))

        for _, row in df.iterrows():
            cursor.execute('''
                INSERT INTO stock_prices (ticker, date, open, high, low, close, volume)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                ticker,
                str(row['Date'].strftime('%Y-%m-%d')),
                float(row['Open']),
                float(row['High']),
                float(row['Low']),
                float(row['Close']),
                int(row['Volume'])
            ))

        conn.commit()
        print(f"Stored {len(df)} rows for {ticker}")

    conn.close()
    print('Done, Data stored in stocks.db')

if __name__ == '__main__':
    fetch_and_store()

