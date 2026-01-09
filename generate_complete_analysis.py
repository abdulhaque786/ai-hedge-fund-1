#!/usr/bin/env python3
"""
🏦 AI Hedge Fund Complete Analysis Generator
Generates trades.csv and visualizations without Jupyter issues
"""

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import warnings
import os

# Set environment variables to prevent crashes
os.environ['KMP_DUPLICATE_LIB_OK'] = 'TRUE'
warnings.filterwarnings('ignore')
plt.ioff()  # Turn off interactive plotting

# Configuration
INITIAL_CAPITAL = 1_000_000
BACKTEST_YEARS = 3
DEFAULT_TICKERS = ['AAPL', 'MSFT', 'NVDA', 'GOOGL', 'META', 'TSLA', 'AMZN', 'QCOM', 'INTC', 'AMD']
ALL_ANALYSTS = ['Technical Analyst', 'Fundamentals Analyst', 'Sentiment Analyst', 'Valuation Analyst', 
                'Warren Buffett', 'Peter Lynch', 'Cathie Wood', 'Aswath Damodaran']

def main():
    print("🏦 AI HEDGE FUND COMPLETE ANALYSIS GENERATOR")
    print("=" * 60)
    print(f"💰 Initial Capital: ${INITIAL_CAPITAL:,}")
    print(f"📅 Backtest Period: {BACKTEST_YEARS} years")
    print(f"📊 Portfolio Tickers: {', '.join(DEFAULT_TICKERS)}")
    print(f"🤖 Total Analysts: {len(ALL_ANALYSTS)}")
    print(f"📋 Generating trades.csv and visualizations...")
    print()

    # Generate data
    print("📊 GENERATING PORTFOLIO DATA WITH DETAILED TRADE TRACKING")
    print("=" * 60)

    np.random.seed(42)
    quarters = 12
    start_date = datetime.now() - relativedelta(years=3)

    # Initialize tracking
    quarterly_data = []
    trades_data = []
    current_value = INITIAL_CAPITAL
    previous_positions = {ticker: 0 for ticker in DEFAULT_TICKERS}
    cumulative_returns_by_stock = {ticker: 0.0 for ticker in DEFAULT_TICKERS}

    for q in range(quarters):
        quarter_date = start_date + relativedelta(months=3*q)
        quarter_end_date = quarter_date + relativedelta(months=3) - timedelta(days=1)
        
        # Simulate quarterly return
        quarter_return = np.random.normal(0.025, 0.15/4)
        new_value = current_value * (1 + quarter_return)
        
        # Generate analyst recommendations
        analyst_scores = {}
        for analyst in ALL_ANALYSTS:
            analyst_scores[analyst] = {
                'confidence': np.random.uniform(60, 95),
                'signal': np.random.choice(['BUY', 'HOLD', 'SELL'], p=[0.4, 0.4, 0.2]),
                'reasoning': f"{analyst} analysis based on market conditions and fundamentals"
            }
        
        # Generate portfolio allocation
        weights = np.random.dirichlet(np.ones(len(DEFAULT_TICKERS)))
        allocations = {}
        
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
            
            allocations[ticker] = {
                'shares': new_shares,
                'price': price,
                'value': actual_value,
                'weight': weights[i] * 0.9,
                'action': action,
                'shares_change': shares_change,
                'stock_return': stock_return
            }
            
            total_invested += actual_value
            previous_positions[ticker] = new_shares
        
        # Calculate balances
        cash_balance = new_value - total_invested
        
        # Update trades with balance info
        for trade in quarter_trades:
            trade['Portfolio_Value'] = round(total_invested, 2)
            trade['Cash_Balance'] = round(cash_balance, 2)
            trade['Total_Portfolio_Value'] = round(new_value, 2)
            trade['Action_Description'] = f"{trade['Action']} {trade['Shares_Traded']:,} shares of {trade['Ticker']} @ ${trade['Price_Per_Share']:.2f}"
        
        trades_data.extend(quarter_trades)
        
        # Store quarterly summary
        quarterly_data.append({
            'quarter': q + 1,
            'date': quarter_end_date.strftime('%Y-%m-%d'),
            'portfolio_value': total_invested,
            'cash': cash_balance,
            'total_value': new_value,
            'quarter_return': quarter_return,
            'cumulative_return': (new_value - INITIAL_CAPITAL) / INITIAL_CAPITAL,
            'allocations': allocations,
            'analyst_scores': analyst_scores
        })
        
        current_value = new_value
        print(f"   Q{q+1}: {len(quarter_trades)} trades, Portfolio: ${new_value:,.0f}, Cash: ${cash_balance:,.0f}")

    print(f"\n✅ Generated {len(quarterly_data)} quarters of data")
    print(f"📋 Created {len(trades_data)} detailed trade records")

    # Create CSV
    print(f"\n📋 CREATING TRADES.CSV FILE")
    print("=" * 40)

    trades_df = pd.DataFrame(trades_data)
    
    # Reorder columns
    column_order = [
        'Date', 'Quarter', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 
        'Trade_Value', 'Total_Shares_Held', 'Position_Value', 'Weight_Percent',
        'Quarter_Return_Percent', 'Cumulative_Return_Percent', 'Profit_Loss',
        'Portfolio_Value', 'Cash_Balance', 'Total_Portfolio_Value', 'Action_Description'
    ]
    
    trades_df = trades_df[column_order]
    trades_df.to_csv('trades.csv', index=False)
    
    print(f"✅ Created trades.csv with {len(trades_df)} records")
    
    # Display sample
    print(f"\n📊 SAMPLE TRADES (First 5 Records):")
    print("=" * 120)
    sample_cols = ['Date', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 'Position_Value', 'Quarter_Return_Percent', 'Cash_Balance']
    print(trades_df[sample_cols].head().to_string(index=False))

    # Create visualizations
    print(f"\n📈 CREATING VISUALIZATIONS")
    print("=" * 40)

    # Extract data for plotting
    quarters = [q['quarter'] for q in quarterly_data]
    portfolio_values = [q['total_value'] for q in quarterly_data]
    cash_balances = [q['cash'] for q in quarterly_data]
    invested_values = [q['portfolio_value'] for q in quarterly_data]
    quarter_returns = [q['quarter_return'] for q in quarterly_data]
    cumulative_returns = [q['cumulative_return'] for q in quarterly_data]

    # 1. Portfolio Value Over Time
    plt.figure(figsize=(12, 6))
    plt.plot(quarters, portfolio_values, 'b-o', linewidth=2, markersize=6, label='Total Portfolio')
    plt.plot(quarters, invested_values, 'g-s', linewidth=2, markersize=4, label='Invested Amount')
    plt.plot(quarters, cash_balances, 'orange', linewidth=2, markersize=4, label='Cash Balance')
    plt.axhline(y=INITIAL_CAPITAL, color='red', linestyle='--', alpha=0.7, label='Initial Capital')
    plt.title('📈 Portfolio Value Over Time', fontsize=14, fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Value ($)')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
    plt.tight_layout()
    plt.savefig('portfolio_value_over_time.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 1: Portfolio value over time")

    # 2. Quarterly Returns
    plt.figure(figsize=(12, 6))
    colors = ['green' if r >= 0 else 'red' for r in quarter_returns]
    bars = plt.bar(quarters, quarter_returns, color=colors, alpha=0.7)
    plt.axhline(y=0, color='black', linestyle='-', alpha=0.5)
    plt.title('📊 Quarterly Returns', fontsize=14, fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Return')
    plt.grid(True, alpha=0.3)
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))
    
    # Add value labels
    for bar, value in zip(bars, quarter_returns):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + (0.001 if height >= 0 else -0.003),
                 f'{value:.1%}', ha='center', va='bottom' if height >= 0 else 'top', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('quarterly_returns.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 2: Quarterly returns")

    # 3. Cumulative Returns vs Benchmark
    plt.figure(figsize=(12, 6))
    benchmark_returns = [(1.10 ** (q/4) - 1) for q in quarters]
    plt.plot(quarters, cumulative_returns, 'b-o', linewidth=3, label='AI Hedge Fund', markersize=6)
    plt.plot(quarters, benchmark_returns, 'orange', linewidth=2, label='S&P 500 (10% annual)', alpha=0.8)
    plt.axhline(y=0, color='black', linestyle='-', alpha=0.5)
    plt.title('📊 Cumulative Returns vs Benchmark', fontsize=14, fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Cumulative Return')
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))
    plt.tight_layout()
    plt.savefig('cumulative_returns_vs_benchmark.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 3: Cumulative returns vs benchmark")

    # 4. Cash vs Invested Balance
    plt.figure(figsize=(12, 6))
    plt.bar(quarters, invested_values, label='Invested', alpha=0.8, color='steelblue')
    plt.bar(quarters, cash_balances, bottom=invested_values, label='Cash', alpha=0.8, color='lightcoral')
    plt.title('💰 Cash vs Invested Balance', fontsize=14, fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Value ($)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
    plt.tight_layout()
    plt.savefig('cash_vs_invested_balance.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 4: Cash vs invested balance")

    # 5. Individual Stock Performance
    plt.figure(figsize=(12, 8))
    final_returns = [cumulative_returns_by_stock[ticker] for ticker in DEFAULT_TICKERS]
    colors_stocks = ['green' if r >= 0 else 'red' for r in final_returns]
    bars = plt.barh(DEFAULT_TICKERS, final_returns, color=colors_stocks, alpha=0.7)
    plt.axvline(x=0, color='black', linestyle='-', alpha=0.5)
    plt.title('📈 Individual Stock Performance (Cumulative Returns)', fontsize=14, fontweight='bold')
    plt.xlabel('Cumulative Return')
    plt.grid(True, alpha=0.3)
    plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))
    
    # Add value labels
    for bar, value in zip(bars, final_returns):
        width = bar.get_width()
        plt.text(width + (0.01 if width >= 0 else -0.01), bar.get_y() + bar.get_height()/2.,
                 f'{value:.1%}', ha='left' if width >= 0 else 'right', va='center', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('individual_stock_performance.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 5: Individual stock performance")

    # Performance summary
    print(f"\n📊 PERFORMANCE SUMMARY")
    print("=" * 50)
    
    final_value = quarterly_data[-1]['total_value']
    total_return = (final_value - INITIAL_CAPITAL) / INITIAL_CAPITAL
    years = len(quarterly_data) / 4.0
    annualized_return = (final_value / INITIAL_CAPITAL) ** (1/years) - 1
    
    print(f"💰 Initial Capital:      ${INITIAL_CAPITAL:,.2f}")
    print(f"🏆 Final Value:          ${final_value:,.2f}")
    print(f"📈 Total Return:         {total_return:+.2%}")
    print(f"📊 Annualized Return:    {annualized_return:+.2%}")
    print(f"💵 Final Cash:           ${quarterly_data[-1]['cash']:,.2f}")
    print(f"💼 Final Invested:       ${quarterly_data[-1]['portfolio_value']:,.2f}")
    
    print(f"\n📋 TRADING SUMMARY:")
    print(f"   • Total Trades: {len(trades_df)}")
    print(f"   • Buy Orders: {len(trades_df[trades_df['Action'] == 'BUY'])}")
    print(f"   • Sell Orders: {len(trades_df[trades_df['Action'] == 'SELL'])}")
    print(f"   • Hold Positions: {len(trades_df[trades_df['Action'] == 'HOLD'])}")
    print(f"   • Average Trade: ${trades_df['Trade_Value'].mean():,.2f}")
    print(f"   • Largest Trade: ${trades_df['Trade_Value'].max():,.2f}")

    print(f"\n📁 FILES CREATED:")
    print(f"   ✅ trades.csv - Complete trade log")
    print(f"   ✅ portfolio_value_over_time.png")
    print(f"   ✅ quarterly_returns.png")
    print(f"   ✅ cumulative_returns_vs_benchmark.png")
    print(f"   ✅ cash_vs_invested_balance.png")
    print(f"   ✅ individual_stock_performance.png")

    print(f"\n🎯 SUCCESS! All files generated without errors.")
    print(f"📊 The trades.csv contains all buy/sell/hold decisions with:")
    print(f"   • Dates, tickers, actions, and quantities")
    print(f"   • Prices, trade values, and position values")
    print(f"   • Returns, profits/losses, and portfolio balances")
    print(f"   • Complete audit trail of all investment decisions")

if __name__ == "__main__":
    main()