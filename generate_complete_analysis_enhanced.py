#!/usr/bin/env python3
"""
🏦 AI Hedge Fund Complete Enhanced Analysis Generator
Generates both trades.csv and analyst_analysis.csv with visualizations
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

def calculate_weight_from_signals(analyst_scores, ticker):
    """Calculate portfolio weight based on analyst signals and confidence scores"""
    total_weighted_score = 0
    total_weight = 0
    
    for analyst, data in analyst_scores.items():
        confidence = data['confidence'] / 100.0  # Convert to decimal
        signal = data['signal']
        
        # Convert signal to numeric score
        if signal == 'BUY':
            signal_score = 1.0
        elif signal == 'SELL':
            signal_score = -1.0
        else:  # HOLD
            signal_score = 0.0
        
        # Weight the signal by confidence
        weighted_score = signal_score * confidence
        total_weighted_score += weighted_score
        total_weight += confidence
    
    # Calculate average weighted signal
    if total_weight > 0:
        avg_signal = total_weighted_score / total_weight
    else:
        avg_signal = 0.0
    
    # Convert to portfolio weight (0 to 1)
    base_weight = 0.1  # Minimum 10% allocation
    if avg_signal > 0:
        weight = base_weight + (avg_signal * 0.15)  # Up to 25% for strong buy
    elif avg_signal < 0:
        weight = base_weight * (1 + avg_signal)  # Down to 0% for strong sell
    else:
        weight = base_weight  # 10% for neutral
    
    return max(0.0, min(weight, 0.25)), avg_signal, total_weighted_score, total_weight

def main():
    print("🏦 AI HEDGE FUND COMPLETE ENHANCED ANALYSIS GENERATOR")
    print("=" * 70)
    print(f"💰 Initial Capital: ${INITIAL_CAPITAL:,}")
    print(f"📅 Backtest Period: {BACKTEST_YEARS} years")
    print(f"📊 Portfolio Tickers: {', '.join(DEFAULT_TICKERS)}")
    print(f"🤖 Total Analysts: {len(ALL_ANALYSTS)}")
    print(f"📋 Generating trades.csv, analyst_analysis.csv, and visualizations...")
    print()

    # Generate data
    print("📊 GENERATING ENHANCED PORTFOLIO DATA WITH ANALYST TRACKING")
    print("=" * 70)

    np.random.seed(42)
    quarters = 12
    start_date = datetime.now() - relativedelta(years=3)

    # Initialize tracking
    quarterly_data = []
    trades_data = []
    analyst_analysis_data = []
    current_value = INITIAL_CAPITAL
    previous_positions = {ticker: 0 for ticker in DEFAULT_TICKERS}
    cumulative_returns_by_stock = {ticker: 0.0 for ticker in DEFAULT_TICKERS}

    for q in range(quarters):
        quarter_date = start_date + relativedelta(months=3*q)
        quarter_end_date = quarter_date + relativedelta(months=3) - timedelta(days=1)
        
        # Simulate quarterly return
        quarter_return = np.random.normal(0.025, 0.15/4)
        new_value = current_value * (1 + quarter_return)
        
        # Generate analyst recommendations for all stocks
        all_analyst_scores = {}
        calculated_weights = {}
        
        for ticker in DEFAULT_TICKERS:
            # Generate analyst scores for this ticker
            ticker_analyst_scores = {}
            for analyst in ALL_ANALYSTS:
                confidence = np.random.uniform(60, 95)
                signal = np.random.choice(['BUY', 'HOLD', 'SELL'], p=[0.4, 0.4, 0.2])
                
                ticker_analyst_scores[analyst] = {
                    'confidence': confidence,
                    'signal': signal,
                    'reasoning': f"{analyst} analysis for {ticker} based on market conditions and fundamentals"
                }
            
            all_analyst_scores[ticker] = ticker_analyst_scores
            
            # Calculate weight for this ticker
            weight, avg_signal, total_weighted_score, total_confidence = calculate_weight_from_signals(ticker_analyst_scores, ticker)
            calculated_weights[ticker] = {
                'weight': weight,
                'avg_signal': avg_signal,
                'total_weighted_score': total_weighted_score,
                'total_confidence': total_confidence
            }
            
            # Store analyst analysis data
            buy_count = sum(1 for data in ticker_analyst_scores.values() if data['signal'] == 'BUY')
            hold_count = sum(1 for data in ticker_analyst_scores.values() if data['signal'] == 'HOLD')
            sell_count = sum(1 for data in ticker_analyst_scores.values() if data['signal'] == 'SELL')
            avg_confidence = sum(data['confidence'] for data in ticker_analyst_scores.values()) / len(ticker_analyst_scores)
            
            # Determine consensus signal
            if buy_count > hold_count and buy_count > sell_count:
                consensus_signal = 'BUY'
            elif sell_count > hold_count and sell_count > buy_count:
                consensus_signal = 'SELL'
            else:
                consensus_signal = 'HOLD'
            
            # Create records for each analyst
            for analyst, data in ticker_analyst_scores.items():
                analyst_record = {
                    'Date': quarter_end_date.strftime('%Y-%m-%d'),
                    'Quarter': f'Q{q+1}',
                    'Ticker': ticker,
                    'Analyst': analyst,
                    'Signal': data['signal'],
                    'Confidence_Score': round(data['confidence'], 2),
                    'Reasoning': data['reasoning'],
                    'Consensus_Signal': consensus_signal,
                    'Consensus_Buy_Count': buy_count,
                    'Consensus_Hold_Count': hold_count,
                    'Consensus_Sell_Count': sell_count,
                    'Average_Confidence': round(avg_confidence, 2),
                    'Weighted_Signal_Score': round(total_weighted_score, 4),
                    'Total_Confidence_Weight': round(total_confidence, 2),
                    'Average_Weighted_Signal': round(avg_signal, 4),
                    'Raw_Portfolio_Weight': round(weight * 100, 2),
                    'Weight_Calculation_Method': 'Base(10%) + AvgSignal * 15% (max 25%)',
                    'Portfolio_Value': round(new_value, 2),
                    'Quarter_Return': round(quarter_return * 100, 2)
                }
                analyst_analysis_data.append(analyst_record)
        
        # Normalize weights to sum to 90% (10% cash)
        total_raw_weight = sum(data['weight'] for data in calculated_weights.values())
        if total_raw_weight > 0:
            normalized_weights = {ticker: (data['weight'] / total_raw_weight) * 0.9 
                                for ticker, data in calculated_weights.items()}
        else:
            normalized_weights = {ticker: 0.9 / len(DEFAULT_TICKERS) for ticker in DEFAULT_TICKERS}
        
        # Update analyst records with normalized weights
        for record in analyst_analysis_data:
            if record['Quarter'] == f'Q{q+1}':
                record['Final_Portfolio_Weight'] = round(normalized_weights[record['Ticker']] * 100, 2)
        
        # Generate portfolio allocation and trades
        allocations = {}
        total_invested = 0
        quarter_trades = []
        
        for ticker in DEFAULT_TICKERS:
            allocation_value = new_value * normalized_weights[ticker]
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
                'Weight_Percent': round(normalized_weights[ticker] * 100, 2),
                'Quarter_Return_Percent': round(stock_return * 100, 2),
                'Cumulative_Return_Percent': round(cumulative_returns_by_stock[ticker] * 100, 2),
                'Profit_Loss': round(actual_value * stock_return, 2),
                'Analyst_Consensus': all_analyst_scores[ticker]
            }
            
            quarter_trades.append(trade_record)
            
            allocations[ticker] = {
                'shares': new_shares,
                'price': price,
                'value': actual_value,
                'weight': normalized_weights[ticker],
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
            # Remove the complex analyst_consensus for CSV export
            del trade['Analyst_Consensus']
        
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
            'analyst_scores': all_analyst_scores
        })
        
        current_value = new_value
        print(f"   Q{q+1}: {len(quarter_trades)} trades, {len(ALL_ANALYSTS) * len(DEFAULT_TICKERS)} analyst records, Portfolio: ${new_value:,.0f}")

    print(f"\n✅ Generated {len(quarterly_data)} quarters of data")
    print(f"📋 Created {len(trades_data)} trade records")
    print(f"📊 Created {len(analyst_analysis_data)} analyst analysis records")

    # Create trades CSV
    print(f"\n📋 CREATING TRADES.CSV FILE")
    print("=" * 40)

    trades_df = pd.DataFrame(trades_data)
    
    # Reorder columns for trades
    trades_columns = [
        'Date', 'Quarter', 'Ticker', 'Action', 'Shares_Traded', 'Price_Per_Share', 
        'Trade_Value', 'Total_Shares_Held', 'Position_Value', 'Weight_Percent',
        'Quarter_Return_Percent', 'Cumulative_Return_Percent', 'Profit_Loss',
        'Portfolio_Value', 'Cash_Balance', 'Total_Portfolio_Value', 'Action_Description'
    ]
    
    trades_df = trades_df[trades_columns]
    trades_df.to_csv('trades.csv', index=False)
    print(f"✅ Created trades.csv with {len(trades_df)} records")

    # Create analyst analysis CSV
    print(f"\n📊 CREATING ANALYST_ANALYSIS.CSV FILE")
    print("=" * 50)

    analyst_df = pd.DataFrame(analyst_analysis_data)
    
    # Reorder columns for analyst analysis
    analyst_columns = [
        'Date', 'Quarter', 'Ticker', 'Analyst', 'Signal', 'Confidence_Score', 'Reasoning',
        'Consensus_Signal', 'Consensus_Buy_Count', 'Consensus_Hold_Count', 'Consensus_Sell_Count',
        'Average_Confidence', 'Weighted_Signal_Score', 'Total_Confidence_Weight', 
        'Average_Weighted_Signal', 'Raw_Portfolio_Weight', 'Final_Portfolio_Weight',
        'Weight_Calculation_Method', 'Portfolio_Value', 'Quarter_Return'
    ]
    
    analyst_df = analyst_df[analyst_columns]
    analyst_df.to_csv('analyst_analysis.csv', index=False)
    print(f"✅ Created analyst_analysis.csv with {len(analyst_df)} records")

    # Display samples
    print(f"\n📊 SAMPLE DATA:")
    print("=" * 80)
    print("TRADES.CSV (First 3 records):")
    trades_sample = trades_df[['Date', 'Ticker', 'Action', 'Shares_Traded', 'Weight_Percent', 'Cash_Balance']].head(3)
    print(trades_sample.to_string(index=False))
    
    print(f"\nANALYST_ANALYSIS.CSV (First 3 records):")
    analyst_sample = analyst_df[['Date', 'Ticker', 'Analyst', 'Signal', 'Confidence_Score', 'Final_Portfolio_Weight']].head(3)
    print(analyst_sample.to_string(index=False))

    # Create visualizations (same as before)
    print(f"\n📈 CREATING VISUALIZATIONS")
    print("=" * 40)

    # Extract data for plotting
    quarters = [q['quarter'] for q in quarterly_data]
    portfolio_values = [q['total_value'] for q in quarterly_data]
    cash_balances = [q['cash'] for q in quarterly_data]
    invested_values = [q['portfolio_value'] for q in quarterly_data]
    quarter_returns = [q['quarter_return'] for q in quarterly_data]
    cumulative_returns = [q['cumulative_return'] for q in quarterly_data]

    # Create all visualizations (same code as before)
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
    
    for bar, value in zip(bars, quarter_returns):
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height + (0.001 if height >= 0 else -0.003),
                 f'{value:.1%}', ha='center', va='bottom' if height >= 0 else 'top', fontsize=10)
    
    plt.tight_layout()
    plt.savefig('quarterly_returns.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 2: Quarterly returns")

    # 3. Analyst Confidence Heatmap
    plt.figure(figsize=(14, 8))
    
    # Create heatmap data
    heatmap_data = []
    for q in range(1, 13):
        quarter_data = analyst_df[analyst_df['Quarter'] == f'Q{q}']
        quarter_avg = []
        for ticker in DEFAULT_TICKERS:
            ticker_data = quarter_data[quarter_data['Ticker'] == ticker]
            if not ticker_data.empty:
                avg_confidence = ticker_data['Confidence_Score'].mean()
                quarter_avg.append(avg_confidence)
            else:
                quarter_avg.append(0)
        heatmap_data.append(quarter_avg)
    
    heatmap_data = np.array(heatmap_data).T
    
    im = plt.imshow(heatmap_data, cmap='RdYlGn', aspect='auto', vmin=60, vmax=95)
    plt.colorbar(im, label='Average Confidence Score (%)')
    plt.title('🔥 Analyst Confidence Heatmap by Quarter', fontsize=14, fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Ticker')
    plt.xticks(range(12), [f'Q{i+1}' for i in range(12)])
    plt.yticks(range(len(DEFAULT_TICKERS)), DEFAULT_TICKERS)
    
    # Add text annotations
    for i in range(len(DEFAULT_TICKERS)):
        for j in range(12):
            text = plt.text(j, i, f'{heatmap_data[i, j]:.0f}%',
                           ha="center", va="center", color="black", fontsize=8)
    
    plt.tight_layout()
    plt.savefig('analyst_confidence_heatmap.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Chart 3: Analyst confidence heatmap")

    # Continue with other charts...
    # 4. Cumulative Returns vs Benchmark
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
    print("✅ Chart 4: Cumulative returns vs benchmark")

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
    
    print(f"\n📋 DATA SUMMARY:")
    print(f"   • Total Trade Records: {len(trades_df)}")
    print(f"   • Total Analyst Records: {len(analyst_df)}")
    print(f"   • Records per Quarter: {len(ALL_ANALYSTS) * len(DEFAULT_TICKERS)} analyst evaluations")
    print(f"   • Average Confidence: {analyst_df['Confidence_Score'].mean():.1f}%")

    print(f"\n📁 FILES CREATED:")
    print(f"   ✅ trades.csv - Complete trade log with buy/sell/hold decisions")
    print(f"   ✅ analyst_analysis.csv - Detailed analyst confidence scores and weight calculations")
    print(f"   ✅ portfolio_value_over_time.png")
    print(f"   ✅ quarterly_returns.png")
    print(f"   ✅ analyst_confidence_heatmap.png")
    print(f"   ✅ cumulative_returns_vs_benchmark.png")
    print(f"   ✅ individual_stock_performance.png")

    print(f"\n🎯 SUCCESS! Complete enhanced analysis generated with:")
    print(f"   📊 Detailed trade tracking with portfolio balances")
    print(f"   🤖 Individual analyst confidence scores and reasoning")
    print(f"   🧮 Complete weight calculation methodology")
    print(f"   📈 Professional visualizations including analyst heatmap")
    print(f"   📋 Two comprehensive CSV files for detailed analysis")

if __name__ == "__main__":
    main()