import sqlite3
import pandas as pd
import numpy as np

DB_PATH = 'stocks.db'

def load_data(ticker=None):
    conn = sqlite3.connect(DB_PATH)

    if ticker:
        query = 'SELECT * FROM stock_prices WHERE ticker = ? ORDER BY date ASC'
        df = pd.read_sql_query(query, conn, params=(ticker,))

    else:
        query = 'SELECT * FROM stock_prices ORDER BY ticker, date ASC'
        df = pd.read_sql_query(query,conn)

    conn.close()
    df['date'] = pd.to_datetime(df['date'])
    
    return df

def moving_averages(df):
    """Add 20-day and 50-day moving averages to dataframe"""
    df = df.copy()
    df['MA20'] = df['close'].rolling(window=20).mean()
    df['MA50'] = df['close'].rolling(window=50).mean()

    return df

def daily_returns(df):
    """Calculate daily percentage returns."""
    df = df.copy()
    df['daily_return'] = df['close'].pct_change() * 100
    return df

def volatility(df):
    """Annualized volatility using std of daily returns."""

    returns = df['close'].pct_change().dropna()

    return np.std(returns) * np.sqrt(252)

def correlation_matrix():
    """Compute correlation matrix of closing prices across tickers."""

    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT ticker, date, close FROM stock_prices', conn)

    conn.close()
    pivot = df.pivot(index='date', columns='ticker', values='close')

    return pivot.corr()

def summary_stats():
    """Print key stats for each ticker"""

    tickers = ['AAPL', 'MSFT', 'NVDA']

    for ticker in tickers:
        df = load_data(ticker)
        df = daily_returns(df)
        vol = volatility(df)
        avg_return = df['daily_return'].mean()
        best_day = df.loc[df['daily_return'].idxmax()]
        worst_day = df.loc[df['daily_return'].idxmin()]

        print(f'\n--- {ticker} ---')
        print(f"Annualized Volatility: {vol:.2%}")
        print(f"Avg Daily Return:      {avg_return:.4f}%")
        print(f"Best Day:  {best_day['date'].date()} | +{best_day['daily_return']:.2f}%")
        print(f"Worst Day: {worst_day['date'].date()} | {worst_day['daily_return']:.2f}%")
 
    print("\n--- Correlation Matrix ---")
    print(correlation_matrix().round(4))

if __name__ == '__main__':
    summary_stats()
