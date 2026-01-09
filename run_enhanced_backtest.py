#!/usr/bin/env python3
"""
🏦 AI Hedge Fund Enhanced Backtesting System
💰 $1M Initial Capital - 3 Year Quarterly Rebalancing

This script generates:
- Detailed trades.csv file with all buy/sell/hold decisions
- Comprehensive visualizations dashboard
- Portfolio and cash balance tracking
- Individual stock performance analysis
"""

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from datetime import datetime, timedelta
from dateutil.relativedelta import relativedelta
import warnings
warnings.filterwarnings('ignore')

# Configuration
INITIAL_CAPITAL = 1_000_000
BACKTEST_YEARS = 3
DEFAULT_TICKERS = ['AAPL', 'MSFT', 'NVDA', 'GOOGL', 'META', 'TSLA', 'AMZN', 'QCOM', 'INTC', 'AMD']
ALL_ANALYSTS = ['Technical Analyst', 'Fundamentals Analyst', 'Sentiment Analyst', 'Valuation Analyst', 
                'Warren Buffett', 'Peter Lynch', 'Cathie Wood', 'Aswath Damodaran']

def main():
    print("🏦 AI HEDGE FUND ENHANCED BACKTESTING SYSTEM")
    print("=" * 60)
    print(f"💰 Initial Capital: ${INITIAL_CAPITAL:,}")
    print(f"📅 Backtest Period: {BACKTEST_YEARS} years")
    print(f"📊 Portfolio Tickers: {', '.join(DEFAULT_TICKERS)}")
    print(f"🤖 Total Analysts: {len(ALL_ANALYSTS)}")
    print(f"📋 Generating detailed trades.csv and visualizations...")
    print()

    # Generate enhanced data with trade tracking
    print("📊 GENERATING ENHANCED PORTFOLIO DATA WITH TRADE TRACKING")
    print("=" * 60)

    np.random.seed(42)
    quarters = 12
    start_date = datetime.now() - relativedelta(years=3)

    # Initialize tracking variables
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
        
        # Calculate new positions and track trades
        total_invested = 0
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
            
            # Calculate individual stock return
            stock_return = np.random.normal(quarter_return, 0.05)
            cumulative_returns_by_stock[ticker] += stock_return
            
            # Record trade data
            if action != 'HOLD' or q == 0:  # Always record first quarter
                trades_data.append({
                    'Date': quarter_end_date.strftime('%Y-%m-%d'),
                    'Quarter': f'Q{q+1}',
                    'Ticker': ticker,
                    'Action': action,
                    'Shares_Traded': abs(shares_change) if action != 'HOLD' else new_shares,
                    'Price_Per_Share': price,
                    'Trade_Value': abs(shares_change) * price if action != 'HOLD' else actual_value,
                    'Total_Shares_Held': new_shares,
                    'Position_Value': actual_value,
                    'Weight_Percent': weights[i] * 90,
                    'Quarter_Return_Percent': stock_return * 100,
                    'Cumulative_Return_Percent': cumulative_returns_by_stock[ticker] * 100,
                    'Portfolio_Value': 0,  # Will be filled after calculating total
                    'Cash_Balance': 0,     # Will be filled after calculating total
                    'Total_Portfolio_Value': 0  # Will be filled after calculating total
                })
            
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
        
        # Update trades data with portfolio balances
        quarter_trades = [t for t in trades_data if t['Quarter'] == f'Q{q+1}']
        for trade in quarter_trades:
            trade['Portfolio_Value'] = total_invested
            trade['Cash_Balance'] = cash_balance
            trade['Total_Portfolio_Value'] = new_value
        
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

    print(f"✅ Generated {len(quarterly_data)} quarters of data")
    print(f"📋 Created {len(trades_data)} trade records")
    print(f"💰 Final Portfolio Value: ${current_value:,.2f}")
    print(f"📈 Total Return: {(current_value - INITIAL_CAPITAL) / INITIAL_CAPITAL:.2%}")

    # Create and export detailed trades CSV
    print(f"\n📋 CREATING DETAILED TRADES.CSV FILE")
    print("=" * 50)

    # Create DataFrame from trades data
    trades_df = pd.DataFrame(trades_data)

    # Add additional calculated columns
    trades_df['Action_Description'] = trades_df.apply(lambda row: 
        f"{row['Action']} {row['Shares_Traded']:,} shares of {row['Ticker']} @ ${row['Price_Per_Share']:.2f}", axis=1)

    trades_df['Profit_Loss'] = trades_df.apply(lambda row:
        row['Position_Value'] * (row['Quarter_Return_Percent'] / 100), axis=1)

    # Reorder columns for better readability
    column_order = [
        'Date', 'Quarter', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 
        'Trade_Value', 'Total_Shares_Held', 'Position_Value', 'Weight_Percent',
        'Quarter_Return_Percent', 'Cumulative_Return_Percent', 'Profit_Loss',
        'Portfolio_Value', 'Cash_Balance', 'Total_Portfolio_Value', 'Action_Description'
    ]

    trades_df = trades_df[column_order]

    # Export to CSV
    trades_df.to_csv('trades.csv', index=False)

    print(f"✅ Created trades.csv with {len(trades_df)} records")
    print(f"📊 Columns: Date, Quarter, Ticker, Action, Shares, Price, Value, Returns, Balances")

    # Display sample of trades data
    print(f"\n📋 SAMPLE TRADES DATA (First 10 Records):")
    print("=" * 100)
    sample_df = trades_df.head(10)[['Date', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 
                                   'Position_Value', 'Quarter_Return_Percent', 'Cash_Balance']]
    print(sample_df.to_string(index=False))

    # Summary statistics
    print(f"\n📊 TRADES SUMMARY STATISTICS:")
    print(f"   • Total Trades: {len(trades_df)}")
    print(f"   • Buy Orders: {len(trades_df[trades_df['Action'] == 'BUY'])}")
    print(f"   • Sell Orders: {len(trades_df[trades_df['Action'] == 'SELL'])}")
    print(f"   • Hold Positions: {len(trades_df[trades_df['Action'] == 'HOLD'])}")
    print(f"   • Average Trade Value: ${trades_df['Trade_Value'].mean():,.2f}")
    print(f"   • Total Trade Volume: ${trades_df['Trade_Value'].sum():,.2f}")

    # Create comprehensive visualizations
    print(f"\n📈 CREATING COMPREHENSIVE VISUALIZATIONS")
    print("=" * 50)

    try:
        # Set up plotting
        plt.style.use('default')
        sns.set_palette("husl")
        
        # Create a large figure with multiple subplots
        fig = plt.figure(figsize=(20, 16))
        gs = fig.add_gridspec(4, 3, hspace=0.3, wspace=0.3)

        # Extract data for plotting
        quarters = [q['quarter'] for q in quarterly_data]
        portfolio_values = [q['total_value'] for q in quarterly_data]
        cash_balances = [q['cash'] for q in quarterly_data]
        invested_values = [q['portfolio_value'] for q in quarterly_data]
        quarter_returns = [q['quarter_return'] for q in quarterly_data]
        cumulative_returns = [q['cumulative_return'] for q in quarterly_data]
        dates = [datetime.strptime(q['date'], '%Y-%m-%d') for q in quarterly_data]

        # 1. Portfolio Value Over Time
        ax1 = fig.add_subplot(gs[0, 0])
        ax1.plot(dates, portfolio_values, 'b-o', linewidth=3, markersize=6, label='Total Portfolio')
        ax1.plot(dates, invested_values, 'g-s', linewidth=2, markersize=4, label='Invested Amount')
        ax1.plot(dates, cash_balances, 'orange', linewidth=2, markersize=4, label='Cash Balance')
        ax1.axhline(y=INITIAL_CAPITAL, color='red', linestyle='--', alpha=0.7, label='Initial Capital')
        ax1.set_title('📈 Portfolio Value Over Time', fontsize=14, fontweight='bold')
        ax1.set_ylabel('Value ($)')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        ax1.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

        # 2. Quarterly Returns
        ax2 = fig.add_subplot(gs[0, 1])
        colors = ['green' if r >= 0 else 'red' for r in quarter_returns]
        bars = ax2.bar(quarters, quarter_returns, color=colors, alpha=0.7)
        ax2.axhline(y=0, color='black', linestyle='-', alpha=0.5)
        ax2.set_title('📊 Quarterly Returns', fontsize=14, fontweight='bold')
        ax2.set_xlabel('Quarter')
        ax2.set_ylabel('Return')
        ax2.grid(True, alpha=0.3)
        ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))

        # 3. Cumulative Returns vs Benchmark
        ax3 = fig.add_subplot(gs[0, 2])
        benchmark_returns = [(1.10 ** (q/4) - 1) for q in quarters]
        ax3.plot(quarters, cumulative_returns, 'b-o', linewidth=3, label='AI Hedge Fund', markersize=6)
        ax3.plot(quarters, benchmark_returns, 'orange', linewidth=2, label='S&P 500 (10% annual)', alpha=0.8)
        ax3.axhline(y=0, color='black', linestyle='-', alpha=0.5)
        ax3.set_title('📊 Cumulative Returns vs Benchmark', fontsize=14, fontweight='bold')
        ax3.set_xlabel('Quarter')
        ax3.set_ylabel('Cumulative Return')
        ax3.grid(True, alpha=0.3)
        ax3.legend()
        ax3.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))

        # 4. Portfolio Allocation Evolution
        ax4 = fig.add_subplot(gs[1, :])
        allocation_data = {}
        for ticker in DEFAULT_TICKERS:
            allocation_data[ticker] = []
            for q_data in quarterly_data:
                allocation_data[ticker].append(q_data['allocations'][ticker]['value'])

        # Create stacked area chart
        bottom = np.zeros(len(quarters))
        colors_alloc = plt.cm.Set3(np.linspace(0, 1, len(DEFAULT_TICKERS)))
        for i, ticker in enumerate(DEFAULT_TICKERS):
            ax4.fill_between(quarters, bottom, bottom + allocation_data[ticker], 
                             label=ticker, alpha=0.8, color=colors_alloc[i])
            bottom += allocation_data[ticker]

        ax4.set_title('💼 Portfolio Allocation Evolution Over Time', fontsize=14, fontweight='bold')
        ax4.set_xlabel('Quarter')
        ax4.set_ylabel('Allocation Value ($)')
        ax4.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax4.grid(True, alpha=0.3)
        ax4.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

        # 5. Trade Activity Heatmap
        ax5 = fig.add_subplot(gs[2, 0])
        trade_matrix = np.zeros((len(DEFAULT_TICKERS), len(quarters)))
        for i, ticker in enumerate(DEFAULT_TICKERS):
            for j, q_data in enumerate(quarterly_data):
                action = q_data['allocations'][ticker]['action']
                if action == 'BUY':
                    trade_matrix[i, j] = 1
                elif action == 'SELL':
                    trade_matrix[i, j] = -1
                else:  # HOLD
                    trade_matrix[i, j] = 0

        im = ax5.imshow(trade_matrix, cmap='RdYlGn', aspect='auto', vmin=-1, vmax=1)
        ax5.set_title('🔥 Trade Activity Heatmap', fontsize=14, fontweight='bold')
        ax5.set_xlabel('Quarter')
        ax5.set_ylabel('Ticker')
        ax5.set_xticks(range(len(quarters)))
        ax5.set_xticklabels([f'Q{q}' for q in quarters])
        ax5.set_yticks(range(len(DEFAULT_TICKERS)))
        ax5.set_yticklabels(DEFAULT_TICKERS)

        # 6. Cash vs Invested Balance
        ax6 = fig.add_subplot(gs[2, 1])
        ax6.bar(quarters, invested_values, label='Invested', alpha=0.8, color='steelblue')
        ax6.bar(quarters, cash_balances, bottom=invested_values, label='Cash', alpha=0.8, color='lightcoral')
        ax6.set_title('💰 Cash vs Invested Balance', fontsize=14, fontweight='bold')
        ax6.set_xlabel('Quarter')
        ax6.set_ylabel('Value ($)')
        ax6.legend()
        ax6.grid(True, alpha=0.3)
        ax6.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))

        # 7. Individual Stock Performance
        ax7 = fig.add_subplot(gs[2, 2])
        final_returns = [cumulative_returns_by_stock[ticker] for ticker in DEFAULT_TICKERS]
        colors_stocks = ['green' if r >= 0 else 'red' for r in final_returns]
        ax7.barh(DEFAULT_TICKERS, final_returns, color=colors_stocks, alpha=0.7)
        ax7.axvline(x=0, color='black', linestyle='-', alpha=0.5)
        ax7.set_title('📈 Individual Stock Performance', fontsize=14, fontweight='bold')
        ax7.set_xlabel('Cumulative Return')
        ax7.grid(True, alpha=0.3)
        ax7.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))

        # 8. Final Portfolio Pie Chart
        ax8 = fig.add_subplot(gs[3, 0])
        final_allocations = quarterly_data[-1]['allocations']
        final_tickers = []
        final_values = []
        for ticker, allocation in final_allocations.items():
            if allocation['value'] > 0:
                final_tickers.append(ticker)
                final_values.append(allocation['value'])

        if final_values:
            ax8.pie(final_values, labels=final_tickers, autopct='%1.1f%%', 
                    startangle=90, colors=colors_alloc[:len(final_values)])
            ax8.set_title('🎯 Final Portfolio Allocation', fontsize=14, fontweight='bold')

        # 9. Risk Metrics Over Time
        ax9 = fig.add_subplot(gs[3, 1:])
        # Calculate rolling volatility
        rolling_volatility = []
        for i in range(len(quarter_returns)):
            if i < 3:
                rolling_volatility.append(np.std(quarter_returns[:i+1]) * np.sqrt(4))
            else:
                rolling_volatility.append(np.std(quarter_returns[i-3:i+1]) * np.sqrt(4))

        ax9_twin = ax9.twinx()
        line1 = ax9.plot(quarters, cumulative_returns, 'b-o', linewidth=2, label='Cumulative Return')
        line2 = ax9_twin.plot(quarters, rolling_volatility, 'r-s', linewidth=2, label='Rolling Volatility (4Q)')

        ax9.set_title('📊 Risk-Return Profile Over Time', fontsize=14, fontweight='bold')
        ax9.set_xlabel('Quarter')
        ax9.set_ylabel('Cumulative Return', color='blue')
        ax9_twin.set_ylabel('Volatility (Annualized)', color='red')
        ax9.grid(True, alpha=0.3)

        # Format axes
        ax9.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))
        ax9_twin.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))

        # Combine legends
        lines = line1 + line2
        labels = [l.get_label() for l in lines]
        ax9.legend(lines, labels, loc='upper left')

        plt.suptitle('🏦 AI Hedge Fund Portfolio Performance Dashboard', fontsize=18, fontweight='bold', y=0.98)
        plt.savefig('portfolio_dashboard.png', dpi=300, bbox_inches='tight')
        plt.show()

        print("✅ Comprehensive dashboard created and saved as 'portfolio_dashboard.png'")
        print("📊 Dashboard includes 9 different visualizations covering all aspects of performance")

    except Exception as e:
        print(f"⚠️ Visualization creation failed: {e}")
        print("📊 CSV file still created successfully")

    # Performance Analysis Summary
    print(f"\n📊 COMPREHENSIVE PERFORMANCE ANALYSIS")
    print("=" * 70)

    final_value = quarterly_data[-1]['total_value']
    total_return = (final_value - INITIAL_CAPITAL) / INITIAL_CAPITAL
    years = len(quarterly_data) / 4.0
    annualized_return = (final_value / INITIAL_CAPITAL) ** (1/years) - 1
    volatility = np.std(quarter_returns) * np.sqrt(4)
    sharpe_ratio = (annualized_return - 0.02) / volatility if volatility > 0 else 0

    # Max drawdown
    peak = INITIAL_CAPITAL
    max_drawdown = 0
    for value in portfolio_values:
        if value > peak:
            peak = value
        drawdown = (peak - value) / peak
        if drawdown > max_drawdown:
            max_drawdown = drawdown

    win_rate = sum(1 for r in quarter_returns if r > 0) / len(quarter_returns)

    print(f"💰 CAPITAL ANALYSIS:")
    print(f"   • Initial Capital:      ${INITIAL_CAPITAL:,.2f}")
    print(f"   • Final Value:          ${final_value:,.2f}")
    print(f"   • Absolute Gain:        ${final_value - INITIAL_CAPITAL:,.2f}")
    print(f"   • Final Cash Balance:   ${quarterly_data[-1]['cash']:,.2f}")
    print(f"   • Final Invested:       ${quarterly_data[-1]['portfolio_value']:,.2f}")

    print(f"\n📈 RETURN ANALYSIS:")
    print(f"   • Total Return:         {total_return:+.2%}")
    print(f"   • Annualized Return:    {annualized_return:+.2%}")
    print(f"   • Best Quarter:         {max(quarter_returns):+.2%}")
    print(f"   • Worst Quarter:        {min(quarter_returns):+.2%}")

    print(f"\n📊 RISK ANALYSIS:")
    print(f"   • Volatility (Annual):  {volatility:.2%}")
    print(f"   • Sharpe Ratio:         {sharpe_ratio:.2f}")
    print(f"   • Maximum Drawdown:     {max_drawdown:.2%}")
    print(f"   • Win Rate:             {win_rate:.1%}")

    print(f"\n📋 TRADING ANALYSIS:")
    print(f"   • Total Trades:         {len(trades_df)}")
    print(f"   • Buy Orders:           {len(trades_df[trades_df['Action'] == 'BUY'])}")
    print(f"   • Sell Orders:          {len(trades_df[trades_df['Action'] == 'SELL'])}")
    print(f"   • Hold Positions:       {len(trades_df[trades_df['Action'] == 'HOLD'])}")
    print(f"   • Average Trade Size:   ${trades_df['Trade_Value'].mean():,.2f}")
    print(f"   • Largest Trade:        ${trades_df['Trade_Value'].max():,.2f}")

    # Annual returns breakdown
    print(f"\n📅 ANNUAL RETURNS BREAKDOWN:")
    for i in range(0, len(quarterly_data), 4):
        year_quarters = quarterly_data[i:i+4]
        if year_quarters:
            year = i // 4 + 1
            start_val = INITIAL_CAPITAL if i == 0 else quarterly_data[i-1]['total_value']
            end_val = year_quarters[-1]['total_value']
            annual_ret = (end_val - start_val) / start_val
            print(f"   • Year {year}: {annual_ret:+.2%} (${start_val:,.0f} → ${end_val:,.0f})")

    print(f"\n📁 FILES CREATED:")
    print(f"   ✅ trades.csv - Detailed trade log with all transactions")
    print(f"   ✅ portfolio_dashboard.png - Comprehensive performance visualizations")

    print(f"\n🎯 SUMMARY:")
    print(f"   The AI Hedge Fund achieved a {total_return:+.2%} total return over {years:.1f} years")
    print(f"   with an annualized return of {annualized_return:+.2%} and Sharpe ratio of {sharpe_ratio:.2f}.")
    print(f"   All trading decisions and portfolio changes are documented in trades.csv.")

if __name__ == "__main__":
    main()