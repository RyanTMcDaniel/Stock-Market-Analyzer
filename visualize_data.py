import sqlite3
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from analyze_data import load_data, moving_averages, daily_returns, correlation_matrix
 
TICKERS = ['AAPL', 'MSFT', 'NVDA']
COLORS  = {'AAPL': '#00C896', 'MSFT': '#4A90E2', 'NVDA': '#F5A623'}
 
def plot_price_with_ma():
    fig, axes = plt.subplots(3, 1, figsize=(14, 12), facecolor='#0F0F0F')
    fig.suptitle('Price & Moving Averages', color='white', fontsize=16, y=0.98)
 
    for ax, ticker in zip(axes, TICKERS):
        df = moving_averages(load_data(ticker))
        color = COLORS[ticker]
 
        ax.set_facecolor('#1A1A1A')
        ax.plot(df['date'], df['close'], color=color, linewidth=1.2, label='Close')
        ax.plot(df['date'], df['MA20'], color='white', linewidth=0.8,
                linestyle='--', alpha=0.6, label='MA20')
        ax.plot(df['date'], df['MA50'], color='gray', linewidth=0.8,
                linestyle='--', alpha=0.6, label='MA50')
 
        ax.set_ylabel('Price ($)', color='white', fontsize=9)
        ax.set_title(ticker, color=color, fontsize=11, loc='left', pad=6)
        ax.tick_params(colors='gray', labelsize=8)
        ax.xaxis.set_major_formatter(mdates.DateFormatter('%b %Y'))
        ax.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
        for spine in ax.spines.values():
            spine.set_edgecolor('#333')
        ax.legend(fontsize=8, facecolor='#1A1A1A', labelcolor='white',
                  framealpha=0.5, loc='upper left')
        ax.grid(axis='y', color='#2A2A2A', linewidth=0.5)
 
    plt.tight_layout()
    plt.savefig('price_ma.png', dpi=150, bbox_inches='tight', facecolor='#0F0F0F')
    print("Saved price_ma.png")
    plt.show()
 
def plot_monthly_returns():
    fig, axes = plt.subplots(1, 3, figsize=(16, 5), facecolor='#0F0F0F')
    fig.suptitle('Avg Monthly Returns (%)', color='white', fontsize=14)
 
    for ax, ticker in zip(axes, TICKERS):
        df = daily_returns(load_data(ticker))
        df['month'] = df['date'].dt.to_period('M')
        monthly = df.groupby('month')['daily_return'].mean()
        color = COLORS[ticker]
        bar_colors = [color if v >= 0 else '#FF4C4C' for v in monthly.values]
 
        ax.set_facecolor('#1A1A1A')
        ax.bar(range(len(monthly)), monthly.values, color=bar_colors, width=0.8)
        ax.axhline(0, color='white', linewidth=0.5, alpha=0.4)
        ax.set_title(ticker, color=color, fontsize=12)
        ax.set_ylabel('Avg Daily Return (%)', color='white', fontsize=8)
        ax.tick_params(colors='gray', labelsize=7)
        ax.set_xticks([])
        for spine in ax.spines.values():
            spine.set_edgecolor('#333')
        ax.grid(axis='y', color='#2A2A2A', linewidth=0.5)
 
    plt.tight_layout()
    plt.savefig('monthly_returns.png', dpi=150, bbox_inches='tight', facecolor='#0F0F0F')
    print("Saved monthly_returns.png")
    plt.show()
 
def plot_correlation():
    corr = correlation_matrix()
    fig, ax = plt.subplots(figsize=(6, 5), facecolor='#0F0F0F')
    ax.set_facecolor('#1A1A1A')
 
    im = ax.imshow(corr.values, cmap='RdYlGn', vmin=-1, vmax=1, aspect='auto')
    plt.colorbar(im, ax=ax).ax.tick_params(colors='white')
 
    tickers = corr.columns.tolist()
    ax.set_xticks(range(len(tickers)))
    ax.set_yticks(range(len(tickers)))
    ax.set_xticklabels(tickers, color='white', fontsize=11)
    ax.set_yticklabels(tickers, color='white', fontsize=11)
 
    for i in range(len(tickers)):
        for j in range(len(tickers)):
            ax.text(j, i, f"{corr.values[i, j]:.2f}",
                    ha='center', va='center', color='black',
                    fontsize=12, fontweight='bold')
 
    ax.set_title('Correlation Matrix', color='white', fontsize=13, pad=12)
    for spine in ax.spines.values():
        spine.set_edgecolor('#333')
 
    plt.tight_layout()
    plt.savefig('correlation.png', dpi=150, bbox_inches='tight', facecolor='#0F0F0F')
    print("Saved correlation.png")
    plt.show()
 
if __name__ == "__main__":
    plot_price_with_ma()
    plot_monthly_returns()
    plot_correlation()
 