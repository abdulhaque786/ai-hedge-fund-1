#!/usr/bin/env python3
"""
🏦 AI Hedge Fund Portfolio Backtesting Simulation
💰 $1M Initial Capital - 3 Year Quarterly Rebalancing

This script demonstrates the portfolio backtesting system with realistic simulation data.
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
INITIAL_CAPITAL = 1_000_000  # $1M initial investment
BACKTEST_YEARS = 3           # 3 years of backtesting
REBALANCE_FREQUENCY = 'quarterly'  # Quarterly rebalancing

# Default Configuration
DEFAULT_TICKERS = ['AAPL', 'MSFT', 'NVDA', 'GOOGL', 'META', 'TSLA', 'AMZN', 'QCOM', 'INTC', 'AMD']
DEFAULT_MODEL = 'gpt-4o'
DEFAULT_PROVIDER = 'OpenAI'

# Specialist Analysts (Always Included)
SPECIALIST_ANALYSTS = [
    'technical_analyst',
    'fundamentals_analyst', 
    'sentiment_analyst',
    'valuation_analyst'
]

# Famous Investors (Selected)
SELECTED_FAMOUS_INVESTORS = [
    'warren_buffett',
    'peter_lynch', 
    'cathie_wood',
    'aswath_damodaran'
]

# Combine all analysts
ALL_SELECTED_ANALYSTS = SPECIALIST_ANALYSTS + SELECTED_FAMOUS_INVESTORS

def main():
    print("🏦 AI HEDGE FUND PORTFOLIO BACKTESTING SIMULATION")
    print("=" * 60)
    print(f"💰 Initial Capital: ${INITIAL_CAPITAL:,}")
    print(f"📅 Backtest Period: {BACKTEST_YEARS} years")
    print(f"🔄 Rebalancing: {REBALANCE_FREQUENCY.title()}")
    print(f"📊 Portfolio Tickers: {', '.join(DEFAULT_TICKERS)}")
    print(f"🧠 LLM Model: {DEFAULT_MODEL} ({DEFAULT_PROVIDER})")
    print(f"🤖 Total Analysts: {len(ALL_SELECTED_ANALYSTS)}")
    print()

    # Generate quarterly data for 3 years
    quarters = 12  # 3 years * 4 quarters
    start_date = datetime.now() - relativedelta(years=3)

    print("📊 GENERATING QUARTERLY SIMULATION DATA")
    print("=" * 50)

    # Simulate quarterly results
    np.random.seed(42)  # For reproducible results
    quarterly_data = []
    current_value = INITIAL_CAPITAL

    for q in range(quarters):
        quarter_date = start_date + relativedelta(months=3*q)
        
        # Simulate quarterly return (based on realistic market performance)
        base_return = 0.025  # Average quarterly return around 2.5%
        volatility = 0.15
        quarter_return = np.random.normal(base_return, volatility/4)
        
        # Apply return
        new_value = current_value * (1 + quarter_return)
        
        # Simulate analyst confidence scores
        analyst_scores = {}
        for analyst in ALL_SELECTED_ANALYSTS:
            analyst_scores[analyst] = {
                'confidence': np.random.uniform(60, 95),
                'signal': np.random.choice(['BUY', 'HOLD', 'SELL'], p=[0.4, 0.4, 0.2])
            }
        
        # Simulate portfolio allocation
        weights = np.random.dirichlet(np.ones(len(DEFAULT_TICKERS)))
        allocations = {}
        for i, ticker in enumerate(DEFAULT_TICKERS):
            allocation_value = new_value * weights[i] * 0.9  # 90% invested, 10% cash
            price = np.random.uniform(100, 300)  # Simulate stock price
            shares = int(allocation_value / price)
            
            allocations[ticker] = {
                'shares': shares,
                'price': price,
                'value': shares * price,
                'weight': weights[i] * 0.9
            }
        
        quarterly_data.append({
            'quarter': q + 1,
            'date': quarter_date.strftime('%Y-%m-%d'),
            'portfolio_value': new_value * 0.9,
            'cash': new_value * 0.1,
            'total_value': new_value,
            'quarter_return': quarter_return,
            'cumulative_return': (new_value - INITIAL_CAPITAL) / INITIAL_CAPITAL,
            'allocations': allocations,
            'analyst_scores': analyst_scores
        })
        
        current_value = new_value

    print(f"✅ Generated {len(quarterly_data)} quarters of simulation data")
    print(f"💰 Final Portfolio Value: ${current_value:,.2f}")
    print(f"📈 Total Return: {(current_value - INITIAL_CAPITAL) / INITIAL_CAPITAL:.2%}")
    print()

    # Display detailed quarterly analysis for first 4 quarters
    print("📊 DETAILED QUARTERLY ANALYSIS (First 4 Quarters)")
    print("=" * 60)

    for i, quarter_data in enumerate(quarterly_data[:4]):
        print(f"\n{'='*50}")
        print(f"🗓️  QUARTER {quarter_data['quarter']} - {quarter_data['date']}")
        print(f"{'='*50}")
        
        # Performance Summary
        print(f"\n📊 PERFORMANCE SUMMARY")
        print(f"💼 Portfolio Value: ${quarter_data['portfolio_value']:,.2f}")
        print(f"💵 Cash Balance: ${quarter_data['cash']:,.2f}")
        print(f"💰 Total Value: ${quarter_data['total_value']:,.2f}")
        print(f"📈 Quarter Return: {quarter_data['quarter_return']:+.2%}")
        print(f"📊 Cumulative Return: {quarter_data['cumulative_return']:+.2%}")
        
        # Analyst Recommendations
        print(f"\n🤖 ANALYST RECOMMENDATIONS")
        print(f"{'Analyst':<20} {'Signal':<8} {'Confidence':<12}")
        print("-" * 45)
        
        total_confidence = 0
        signal_counts = {'BUY': 0, 'HOLD': 0, 'SELL': 0}
        
        for analyst, scores in quarter_data['analyst_scores'].items():
            analyst_name = analyst.replace('_', ' ').title()[:19]
            signal = scores['signal']
            confidence = scores['confidence']
            
            print(f"{analyst_name:<20} {signal:<8} {confidence:<12.1f}%")
            total_confidence += confidence
            signal_counts[signal] += 1
        
        avg_confidence = total_confidence / len(quarter_data['analyst_scores'])
        print(f"\n🎯 Consensus: {signal_counts['BUY']} BUY, {signal_counts['HOLD']} HOLD, {signal_counts['SELL']} SELL")
        print(f"📊 Average Confidence: {avg_confidence:.1f}%")
        
        # Portfolio Allocation (Top 5)
        print(f"\n💼 TOP 5 PORTFOLIO POSITIONS")
        print(f"{'Ticker':<8} {'Shares':<10} {'Price':<10} {'Value':<12} {'Weight':<8}")
        print("-" * 55)
        
        # Sort allocations by value
        sorted_allocations = sorted(quarter_data['allocations'].items(), 
                                  key=lambda x: x[1]['value'], reverse=True)
        
        for ticker, allocation in sorted_allocations[:5]:
            if allocation['shares'] > 0:
                print(f"{ticker:<8} {allocation['shares']:<10,} ${allocation['price']:<9.2f} ${allocation['value']:<11,.0f} {allocation['weight']:<8.1%}")

    print(f"\n... (showing first 4 quarters in detail)")
    print(f"📊 Total quarters analyzed: {len(quarterly_data)}")

    # Calculate comprehensive performance metrics
    print(f"\n📊 COMPREHENSIVE PERFORMANCE ANALYSIS")
    print("=" * 60)
    
    final_value = quarterly_data[-1]['total_value']
    total_return = (final_value - INITIAL_CAPITAL) / INITIAL_CAPITAL
    
    # Extract quarter returns for calculations
    quarter_returns = [q['quarter_return'] for q in quarterly_data]
    
    # Annualized return
    years = len(quarterly_data) / 4.0
    annualized_return = (final_value / INITIAL_CAPITAL) ** (1/years) - 1
    
    # Volatility (quarterly)
    volatility = np.std(quarter_returns) * np.sqrt(4)  # Annualized
    
    # Sharpe ratio (assuming 2% risk-free rate)
    risk_free_rate = 0.02
    sharpe_ratio = (annualized_return - risk_free_rate) / volatility if volatility > 0 else 0
    
    # Maximum drawdown
    portfolio_values = [q['total_value'] for q in quarterly_data]
    peak = INITIAL_CAPITAL
    max_drawdown = 0.0
    for value in portfolio_values:
        if value > peak:
            peak = value
        drawdown = (peak - value) / peak
        if drawdown > max_drawdown:
            max_drawdown = drawdown
    
    # Win rate
    positive_quarters = sum(1 for r in quarter_returns if r > 0)
    win_rate = positive_quarters / len(quarter_returns)
    
    # Best and worst quarters
    best_quarter = max(quarter_returns)
    worst_quarter = min(quarter_returns)
    
    print(f"💰 Initial Capital:      ${INITIAL_CAPITAL:,.2f}")
    print(f"🏆 Final Value:          ${final_value:,.2f}")
    print(f"📈 Total Return:         {total_return:+.2%}")
    print(f"📊 Annualized Return:    {annualized_return:+.2%}")
    print(f"📉 Volatility:           {volatility:.2%}")
    print(f"⚡ Sharpe Ratio:         {sharpe_ratio:.2f}")
    print(f"🔻 Max Drawdown:         {max_drawdown:.2%}")
    print(f"🎯 Win Rate:             {win_rate:.1%}")
    print(f"🚀 Best Quarter:         {best_quarter:+.2%}")
    print(f"💥 Worst Quarter:        {worst_quarter:+.2%}")
    print(f"📅 Analysis Period:      {years:.1f} years ({len(quarterly_data)} quarters)")

    # Calculate annual returns
    print(f"\n📅 ANNUAL RETURNS BREAKDOWN")
    print("=" * 40)
    
    # Group quarters by year and calculate annual returns
    for i in range(0, len(quarterly_data), 4):
        year_quarters = quarterly_data[i:i+4]
        if year_quarters:
            year = i // 4 + 1
            start_value = INITIAL_CAPITAL if i == 0 else quarterly_data[i-1]['total_value']
            end_value = year_quarters[-1]['total_value']
            annual_return = (end_value - start_value) / start_value
            print(f"📊 Year {year}: {annual_return:+.2%}")

    # Summary table
    print(f"\n📋 QUARTERLY SUMMARY TABLE")
    print("=" * 80)
    
    print(f"{'Quarter':<10} {'Date':<12} {'Total Value':<15} {'Q Return':<10} {'Cum Return':<12}")
    print("-" * 80)
    
    for q in quarterly_data:
        print(f"Q{q['quarter']:<9} {q['date']:<12} ${q['total_value']:<14,.0f} {q['quarter_return']:+<9.2%} {q['cumulative_return']:+<11.2%}")

    print(f"\n✅ PORTFOLIO BACKTESTING SIMULATION COMPLETE!")
    print(f"🎯 This demonstrates the detailed analysis capabilities of the AI Hedge Fund system")
    print(f"📊 Final Performance: {total_return:+.2%} total return over {years:.1f} years")
    print(f"📈 Annualized Performance: {annualized_return:+.2%}")
    
    print(f"\n🔧 NEXT STEPS:")
    print(f"1. Run the working Jupyter notebook: launch_working_notebook.bat")
    print(f"2. Customize tickers and analysts in the notebook cells")
    print(f"3. For real AI analysis, ensure all dependencies are properly installed")

if __name__ == "__main__":
    main()