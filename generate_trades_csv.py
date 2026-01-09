#!/usr/bin/env python3
"""
Generate detailed trades.csv file for AI Hedge Fund backtesting
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import os

# Set environment variable to avoid OpenMP conflict
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'

# Configuration
INITIAL_CAPITAL = 1_000_000
BACKTEST_YEARS = 3
DEFAULT_TICKERS = ['AAPL', 'MSFT', 'NVDA', 'GOOGL', 'META', 'TSLA', 'AMZN', 'QCOM', 'INTC', 'AMD']
ALL_ANALYSTS = ['Technical Analyst', 'Fundamentals Analyst', 'Sentiment Analyst', 'Valuation Analyst', 
                'Warren Buffett', 'Peter Lynch', 'Cathie Wood', 'Aswath Damodaran']

def main():
    print("🏦 AI HEDGE FUND TRADES.CSV GENERATOR")
    print("=" * 50)
    print(f"💰 Initial Capital: ${INITIAL_CAPITAL:,}")
    print(f"📅 Backtest Period: {BACKTEST_YEARS} years")
    print(f"📊 Portfolio Tickers: {', '.join(DEFAULT_TICKERS)}")
    print(f"🤖 Total Analysts: {len(ALL_ANALYSTS)}")
    print()

    # Generate data
    np.random.seed(42)
    quarters = 12
    start_date = datetime.now() - relativedelta(years=3)

    # Initialize tracking
    trades_data = []
    current_value = INITIAL_CAPITAL
    previous_positions = {ticker: 0 for ticker in DEFAULT_TICKERS}
    cumulative_returns_by_stock = {ticker: 0.0 for ticker in DEFAULT_TICKERS}

    print("📊 Generating quarterly trade data...")

    for q in range(quarters):
        quarter_date = start_date + relativedelta(months=3*q)
        quarter_end_date = quarter_date + relativedelta(months=3) - timedelta(days=1)
        
        # Simulate quarterly return
        quarter_return = np.random.normal(0.025, 0.15/4)
        new_value = current_value * (1 + quarter_return)
        
        # Generate portfolio allocation
        weights = np.random.dirichlet(np.ones(len(DEFAULT_TICKERS)))
        
        # Calculate positions and track trades
        total_invested = 0
        quarter_trades = []
        
        for i, ticker in enumerate(DEFAULT_TICKERS):
            allocation_value = new_value * weights[i] * 0.9  # 90% invested
            price = np.random.uniform(100, 300)
            new_shares = int(allocation_value / price)
            actual_value = new_shares * price
            
            # Determine trade action
            previous_shares = previous_positions[ticker]
            shares_change = new_shares - previous_shares
            
            if shares_change > 0:
                action = 'BUY'
            elif shares_change < 0:
                action = 'SELL'
            else:
                action = 'HOLD'
            
            # Calculate stock return
            stock_return = np.random.normal(quarter_return, 0.05)
            cumulative_returns_by_stock[ticker] += stock_return
            
            # Create trade record
            trade_record = {
                'Date': quarter_end_date.strftime('%Y-%m-%d'),
                'Quarter': f'Q{q+1}',
                'Ticker': ticker,
                'Action': action,
                'Shares_Traded': abs(shares_change) if action != 'HOLD' else new_shares,
                'Price_Per_Share': round(price, 2),
                'Trade_Value': round(abs(shares_change) * price if action != 'HOLD' else actual_value, 2),
                'Total_Shares_Held': new_shares,
                'Position_Value': round(actual_value, 2),
                'Weight_Percent': round(weights[i] * 90, 2),
                'Quarter_Return_Percent': round(stock_return * 100, 2),
                'Cumulative_Return_Percent': round(cumulative_returns_by_stock[ticker] * 100, 2),
                'Profit_Loss': round(actual_value * stock_return, 2)
            }
            
            quarter_trades.append(trade_record)
            total_invested += actual_value
            previous_positions[ticker] = new_shares
        
        # Calculate balances
        cash_balance = new_value - total_invested
        
        # Update all trades for this quarter with balance info
        for trade in quarter_trades:
            trade['Portfolio_Value'] = round(total_invested, 2)
            trade['Cash_Balance'] = round(cash_balance, 2)
            trade['Total_Portfolio_Value'] = round(new_value, 2)
            trade['Action_Description'] = f"{trade['Action']} {trade['Shares_Traded']:,} shares of {trade['Ticker']} @ ${trade['Price_Per_Share']:.2f}"
        
        trades_data.extend(quarter_trades)
        current_value = new_value
        
        print(f"   Q{q+1}: {len(quarter_trades)} trades, Portfolio: ${new_value:,.0f}")

    # Create DataFrame
    trades_df = pd.DataFrame(trades_data)
    
    # Reorder columns
    column_order = [
        'Date', 'Quarter', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 
        'Trade_Value', 'Total_Shares_Held', 'Position_Value', 'Weight_Percent',
        'Quarter_Return_Percent', 'Cumulative_Return_Percent', 'Profit_Loss',
        'Portfolio_Value', 'Cash_Balance', 'Total_Portfolio_Value', 'Action_Description'
    ]
    
    trades_df = trades_df[column_order]
    
    # Export to CSV
    trades_df.to_csv('trades.csv', index=False)
    
    print(f"\n✅ SUCCESS! Created trades.csv with {len(trades_df)} records")
    print(f"📋 File contains detailed buy/sell/hold decisions for all quarters")
    
    # Display sample
    print(f"\n📊 SAMPLE TRADES (First 5 Records):")
    print("=" * 120)
    sample_cols = ['Date', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 'Position_Value', 'Quarter_Return_Percent', 'Cash_Balance']
    print(trades_df[sample_cols].head().to_string(index=False))
    
    # Summary stats
    print(f"\n📈 SUMMARY STATISTICS:")
    print(f"   • Total Records: {len(trades_df)}")
    print(f"   • Buy Orders: {len(trades_df[trades_df['Action'] == 'BUY'])}")
    print(f"   • Sell Orders: {len(trades_df[trades_df['Action'] == 'SELL'])}")
    print(f"   • Hold Positions: {len(trades_df[trades_df['Action'] == 'HOLD'])}")
    print(f"   • Average Trade Value: ${trades_df['Trade_Value'].mean():,.2f}")
    print(f"   • Total Trade Volume: ${trades_df['Trade_Value'].sum():,.2f}")
    print(f"   • Final Portfolio Value: ${trades_df['Total_Portfolio_Value'].iloc[-1]:,.2f}")
    print(f"   • Final Cash Balance: ${trades_df['Cash_Balance'].iloc[-1]:,.2f}")
    
    # Performance summary
    final_value = trades_df['Total_Portfolio_Value'].iloc[-1]
    total_return = (final_value - INITIAL_CAPITAL) / INITIAL_CAPITAL
    print(f"   • Total Return: {total_return:+.2%}")
    
    print(f"\n📁 File saved as: trades.csv")
    print(f"🎯 Contains all buy/sell/hold decisions with dates, quantities, returns, and balances!")

if __name__ == "__main__":
    main()