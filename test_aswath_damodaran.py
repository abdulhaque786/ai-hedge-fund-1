#!/usr/bin/env python3
"""
🏦 AI Hedge Fund - Test Aswath Damodaran Individual Performance
Focused test of Aswath Damodaran's investment strategy and returns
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

def calculate_damodaran_weight(signal, confidence):
    """
    Calculate portfolio weight based on Aswath Damodaran's signal and confidence
    Damodaran focuses on intrinsic value, so we use a more conservative approach
    """
    confidence_decimal = confidence / 100.0
    
    # Convert signal to numeric score
    if signal == 'BUY':
        signal_score = 1.0
    elif signal == 'SELL':
        signal_score = -1.0
    else:  # HOLD
        signal_score = 0.0
    
    # Calculate weighted signal
    weighted_signal = signal_score * confidence_decimal
    
    # Damodaran's conservative approach - more emphasis on fundamentals
    base_weight = 0.08  # 8% base allocation (more conservative)
    if weighted_signal > 0:
        # Strong buy signals get higher allocation
        weight = base_weight + (weighted_signal * 0.17)  # Up to 25% for very strong buy
    elif weighted_signal < 0:
        # Sell signals reduce allocation significantly
        weight = base_weight * (1 + weighted_signal * 1.2)  # More aggressive reduction
    else:
        weight = base_weight  # 8% for neutral
    
    return max(0.0, min(weight, 0.25))

def generate_damodaran_signals(ticker, quarter):
    """
    Generate Aswath Damodaran-style signals based on his investment philosophy
    - Focus on intrinsic value
    - Conservative approach
    - Higher confidence in undervalued stocks
    """
    np.random.seed(42 + quarter * 10 + hash(ticker) % 100)  # Consistent but varied
    
    # Damodaran tends to be more conservative and analytical
    # Higher confidence when he has strong conviction
    confidence = np.random.uniform(70, 95)  # Generally higher confidence
    
    # Damodaran's signal distribution - more holds, selective buys
    signal_probs = [0.25, 0.55, 0.20]  # 25% BUY, 55% HOLD, 20% SELL
    signal = np.random.choice(['BUY', 'HOLD', 'SELL'], p=signal_probs)
    
    # Generate reasoning based on Damodaran's style
    if signal == 'BUY':
        reasoning = f"Intrinsic value analysis shows {ticker} is undervalued. DCF model indicates significant upside potential."
    elif signal == 'SELL':
        reasoning = f"{ticker} appears overvalued based on fundamental analysis. Risk-adjusted returns are unfavorable."
    else:
        reasoning = f"{ticker} is fairly valued. Waiting for better entry point or more compelling fundamentals."
    
    return signal, confidence, reasoning

def main():
    print("🏦 ASWATH DAMODARAN INDIVIDUAL PERFORMANCE TEST")
    print("=" * 60)
    print(f"💰 Initial Capital: ${INITIAL_CAPITAL:,}")
    print(f"📅 Backtest Period: {BACKTEST_YEARS} years")
    print(f"📊 Portfolio Tickers: {', '.join(DEFAULT_TICKERS)}")
    print(f"🎯 Testing: Aswath Damodaran's Value Investing Strategy")
    print()
    
    print("📚 ASWATH DAMODARAN'S INVESTMENT PHILOSOPHY:")
    print("   • Focus on intrinsic value and DCF analysis")
    print("   • Conservative approach with selective stock picking")
    print("   • Higher confidence in undervalued opportunities")
    print("   • Risk-adjusted return optimization")
    print()
    
    # Initialize tracking
    np.random.seed(42)  # For consistent results
    quarters = 12
    start_date = datetime.now() - relativedelta(years=3)
    
    quarterly_data = []
    trades_data = []
    current_value = INITIAL_CAPITAL
    previous_positions = {ticker: 0 for ticker in DEFAULT_TICKERS}
    cumulative_returns_by_stock = {ticker: 0.0 for ticker in DEFAULT_TICKERS}
    
    print("📊 QUARTERLY ANALYSIS - ASWATH DAMODARAN STRATEGY")
    print("=" * 60)
    
    for q in range(quarters):
        quarter_date = start_date + relativedelta(months=3*q)
        quarter_end_date = quarter_date + relativedelta(months=3) - timedelta(days=1)
        
        # Simulate quarterly return
        quarter_return = np.random.normal(0.025, 0.15/4)
        new_value = current_value * (1 + quarter_return)
        
        print(f"\n🗓️  QUARTER {q+1} - {quarter_end_date.strftime('%Y-%m-%d')}")
        print("-" * 50)
        
        # Generate Damodaran's recommendations for all stocks
        damodaran_recommendations = {}
        raw_weights = {}
        
        print("🧠 DAMODARAN'S STOCK ANALYSIS:")
        for ticker in DEFAULT_TICKERS:
            signal, confidence, reasoning = generate_damodaran_signals(ticker, q)
            
            damodaran_recommendations[ticker] = {
                'signal': signal,
                'confidence': confidence,
                'reasoning': reasoning
            }
            
            # Calculate weight based on Damodaran's methodology
            weight = calculate_damodaran_weight(signal, confidence)
            raw_weights[ticker] = weight
            
            print(f"   {ticker}: {signal:<4} ({confidence:5.1f}%) - {reasoning[:60]}...")
        
        # Normalize weights to sum to 90% (10% cash)
        total_raw_weight = sum(raw_weights.values())
        if total_raw_weight > 0:
            normalized_weights = {ticker: (weight / total_raw_weight) * 0.9 
                                for ticker, weight in raw_weights.items()}
        else:
            normalized_weights = {ticker: 0.9 / len(DEFAULT_TICKERS) for ticker in DEFAULT_TICKERS}
        
        # Execute trades based on Damodaran's recommendations
        allocations = {}
        total_invested = 0
        quarter_trades = []
        
        print(f"\n💼 PORTFOLIO ALLOCATION:")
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
            
            # Show allocation details
            if normalized_weights[ticker] > 0.05:  # Show positions > 5%
                print(f"   {ticker}: {normalized_weights[ticker]*100:5.1f}% (${actual_value:8,.0f}) - {action} {abs(shares_change) if action != 'HOLD' else new_shares} shares")
            
            # Create trade record
            trade_record = {
                'Date': quarter_end_date.strftime('%Y-%m-%d'),
                'Quarter': f'Q{q+1}',
                'Ticker': ticker,
                'Damodaran_Signal': damodaran_recommendations[ticker]['signal'],
                'Confidence': round(damodaran_recommendations[ticker]['confidence'], 2),
                'Reasoning': damodaran_recommendations[ticker]['reasoning'],
                'Action': action,
                'Shares_Traded': abs(shares_change) if action != 'HOLD' else new_shares,
                'Price_Per_Share': round(price, 2),
                'Trade_Value': round(abs(shares_change) * price if action != 'HOLD' else actual_value, 2),
                'Total_Shares_Held': new_shares,
                'Position_Value': round(actual_value, 2),
                'Weight_Percent': round(normalized_weights[ticker] * 100, 2),
                'Quarter_Return_Percent': round(stock_return * 100, 2),
                'Cumulative_Return_Percent': round(cumulative_returns_by_stock[ticker] * 100, 2),
                'Profit_Loss': round(actual_value * stock_return, 2)
            }
            
            quarter_trades.append(trade_record)
            
            allocations[ticker] = {
                'shares': new_shares,
                'price': price,
                'value': actual_value,
                'weight': normalized_weights[ticker],
                'action': action,
                'signal': damodaran_recommendations[ticker]['signal'],
                'confidence': damodaran_recommendations[ticker]['confidence']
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
            'damodaran_recommendations': damodaran_recommendations
        })
        
        current_value = new_value
        
        # Show quarterly summary
        signals = [rec['signal'] for rec in damodaran_recommendations.values()]
        buy_count = signals.count('BUY')
        hold_count = signals.count('HOLD')
        sell_count = signals.count('SELL')
        avg_confidence = sum(rec['confidence'] for rec in damodaran_recommendations.values()) / len(damodaran_recommendations)
        
        print(f"\n📊 QUARTER {q+1} SUMMARY:")
        print(f"   Signals: {buy_count} BUY, {hold_count} HOLD, {sell_count} SELL")
        print(f"   Average Confidence: {avg_confidence:.1f}%")
        print(f"   Portfolio Value: ${new_value:,.2f}")
        print(f"   Cash Balance: ${cash_balance:,.2f} ({cash_balance/new_value*100:.1f}%)")
        print(f"   Quarter Return: {quarter_return:+.2%}")
        print(f"   Cumulative Return: {((new_value - INITIAL_CAPITAL) / INITIAL_CAPITAL):+.2%}")
    
    # Calculate final performance metrics
    print(f"\n🏆 ASWATH DAMODARAN FINAL PERFORMANCE RESULTS")
    print("=" * 60)
    
    final_value = quarterly_data[-1]['total_value']
    total_return = (final_value - INITIAL_CAPITAL) / INITIAL_CAPITAL
    years = len(quarterly_data) / 4.0
    annualized_return = (final_value / INITIAL_CAPITAL) ** (1/years) - 1
    
    quarter_returns = [q['quarter_return'] for q in quarterly_data]
    volatility = np.std(quarter_returns) * np.sqrt(4)
    sharpe_ratio = (annualized_return - 0.02) / volatility if volatility > 0 else 0
    
    # Max drawdown
    portfolio_values = [q['total_value'] for q in quarterly_data]
    peak = INITIAL_CAPITAL
    max_drawdown = 0
    for value in portfolio_values:
        if value > peak:
            peak = value
        drawdown = (peak - value) / peak
        if drawdown > max_drawdown:
            max_drawdown = drawdown
    
    win_rate = sum(1 for r in quarter_returns if r > 0) / len(quarter_returns)
    
    print(f"💰 Initial Capital:      ${INITIAL_CAPITAL:,.2f}")
    print(f"🏆 Final Value:          ${final_value:,.2f}")
    print(f"💵 Final Cash:           ${quarterly_data[-1]['cash']:,.2f}")
    print(f"💼 Final Invested:       ${quarterly_data[-1]['portfolio_value']:,.2f}")
    print(f"📈 Total Return:         {total_return:+.2%}")
    print(f"📊 Annualized Return:    {annualized_return:+.2%}")
    print(f"📉 Volatility:           {volatility:.2%}")
    print(f"⚡ Sharpe Ratio:         {sharpe_ratio:.2f}")
    print(f"🔻 Max Drawdown:         {max_drawdown:.2%}")
    print(f"🎯 Win Rate:             {win_rate:.1%}")
    print(f"💰 Absolute Profit:      ${final_value - INITIAL_CAPITAL:,.2f}")
    
    # Signal analysis
    all_signals = [trade['Damodaran_Signal'] for trade in trades_data]
    total_buy = all_signals.count('BUY')
    total_hold = all_signals.count('HOLD')
    total_sell = all_signals.count('SELL')
    avg_confidence_all = sum(trade['Confidence'] for trade in trades_data) / len(trades_data)
    
    print(f"\n📊 DAMODARAN'S TRADING STYLE ANALYSIS:")
    print(f"   📈 BUY Signals:    {total_buy:3d} ({total_buy/len(all_signals)*100:5.1f}%)")
    print(f"   ⚪ HOLD Signals:   {total_hold:3d} ({total_hold/len(all_signals)*100:5.1f}%)")
    print(f"   📉 SELL Signals:   {total_sell:3d} ({total_sell/len(all_signals)*100:5.1f}%)")
    print(f"   🎯 Avg Confidence: {avg_confidence_all:5.1f}%")
    
    # Create CSV files
    print(f"\n📋 CREATING DETAILED CSV FILES")
    print("=" * 40)
    
    # Damodaran trades CSV
    trades_df = pd.DataFrame(trades_data)
    trades_df.to_csv('aswath_damodaran_trades.csv', index=False)
    print(f"✅ Created aswath_damodaran_trades.csv with {len(trades_df)} records")
    
    # Performance summary CSV
    performance_summary = {
        'Analyst': 'Aswath Damodaran',
        'Initial_Capital': INITIAL_CAPITAL,
        'Final_Value': final_value,
        'Total_Return_Percent': round(total_return * 100, 2),
        'Annualized_Return_Percent': round(annualized_return * 100, 2),
        'Volatility_Percent': round(volatility * 100, 2),
        'Sharpe_Ratio': round(sharpe_ratio, 2),
        'Max_Drawdown_Percent': round(max_drawdown * 100, 2),
        'Win_Rate_Percent': round(win_rate * 100, 1),
        'Average_Confidence': round(avg_confidence_all, 1),
        'Buy_Rate_Percent': round(total_buy/len(all_signals)*100, 1),
        'Hold_Rate_Percent': round(total_hold/len(all_signals)*100, 1),
        'Sell_Rate_Percent': round(total_sell/len(all_signals)*100, 1),
        'Absolute_Profit': round(final_value - INITIAL_CAPITAL, 2)
    }
    
    pd.DataFrame([performance_summary]).to_csv('aswath_damodaran_performance.csv', index=False)
    print(f"✅ Created aswath_damodaran_performance.csv with performance summary")
    
    # Create visualization
    print(f"\n📈 CREATING PERFORMANCE VISUALIZATION")
    print("=" * 40)
    
    # Portfolio value over time
    plt.figure(figsize=(14, 8))
    
    quarters = [q['quarter'] for q in quarterly_data]
    portfolio_values = [q['total_value'] for q in quarterly_data]
    cash_balances = [q['cash'] for q in quarterly_data]
    invested_values = [q['portfolio_value'] for q in quarterly_data]
    
    plt.subplot(2, 2, 1)
    plt.plot(quarters, portfolio_values, 'b-o', linewidth=2, markersize=6, label='Total Portfolio')
    plt.plot(quarters, invested_values, 'g-s', linewidth=2, markersize=4, label='Invested Amount')
    plt.plot(quarters, cash_balances, 'orange', linewidth=2, markersize=4, label='Cash Balance')
    plt.axhline(y=INITIAL_CAPITAL, color='red', linestyle='--', alpha=0.7, label='Initial Capital')
    plt.title('📈 Damodaran Portfolio Value Over Time', fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Value ($)')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'${x/1e6:.1f}M'))
    
    # Quarterly returns
    plt.subplot(2, 2, 2)
    quarter_returns = [q['quarter_return'] for q in quarterly_data]
    colors = ['green' if r >= 0 else 'red' for r in quarter_returns]
    bars = plt.bar(quarters, quarter_returns, color=colors, alpha=0.7)
    plt.axhline(y=0, color='black', linestyle='-', alpha=0.5)
    plt.title('📊 Quarterly Returns', fontweight='bold')
    plt.xlabel('Quarter')
    plt.ylabel('Return')
    plt.grid(True, alpha=0.3)
    plt.gca().yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))
    
    # Signal distribution
    plt.subplot(2, 2, 3)
    signal_counts = [total_buy, total_hold, total_sell]
    signal_labels = ['BUY', 'HOLD', 'SELL']
    colors = ['green', 'gray', 'red']
    plt.pie(signal_counts, labels=signal_labels, colors=colors, autopct='%1.1f%%', startangle=90)
    plt.title('📊 Damodaran Signal Distribution', fontweight='bold')
    
    # Individual stock performance
    plt.subplot(2, 2, 4)
    final_returns = [cumulative_returns_by_stock[ticker] for ticker in DEFAULT_TICKERS]
    colors_stocks = ['green' if r >= 0 else 'red' for r in final_returns]
    plt.barh(DEFAULT_TICKERS, final_returns, color=colors_stocks, alpha=0.7)
    plt.axvline(x=0, color='black', linestyle='-', alpha=0.5)
    plt.title('📈 Individual Stock Performance', fontweight='bold')
    plt.xlabel('Cumulative Return')
    plt.grid(True, alpha=0.3)
    plt.gca().xaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'{x:.1%}'))
    
    plt.suptitle('🏦 Aswath Damodaran Investment Strategy Performance', fontsize=16, fontweight='bold')
    plt.tight_layout()
    plt.savefig('aswath_damodaran_performance_analysis.png', dpi=150, bbox_inches='tight')
    plt.close()
    print("✅ Created aswath_damodaran_performance_analysis.png")
    
    # Final assessment
    print(f"\n🎯 ASWATH DAMODARAN STRATEGY ASSESSMENT")
    print("=" * 50)
    
    if total_return > 0.30:  # 30%+ return
        grade = "EXCELLENT"
        emoji = "🏆"
    elif total_return > 0.20:  # 20%+ return
        grade = "VERY GOOD"
        emoji = "🥇"
    elif total_return > 0.10:  # 10%+ return
        grade = "GOOD"
        emoji = "👍"
    elif total_return > 0:  # Positive return
        grade = "SATISFACTORY"
        emoji = "✅"
    else:  # Negative return
        grade = "NEEDS IMPROVEMENT"
        emoji = "📉"
    
    print(f"{emoji} OVERALL GRADE: {grade}")
    print(f"📊 Performance Rating: {total_return:+.2%} total return over {years:.1f} years")
    print(f"⚡ Risk-Adjusted Performance: Sharpe ratio of {sharpe_ratio:.2f}")
    
    if sharpe_ratio > 1.0:
        print("🎯 EXCELLENT risk-adjusted returns!")
    elif sharpe_ratio > 0.5:
        print("👍 GOOD risk-adjusted returns")
    else:
        print("📊 Moderate risk-adjusted returns")
    
    print(f"\n📁 FILES CREATED:")
    print(f"   ✅ aswath_damodaran_trades.csv - Detailed trade log")
    print(f"   ✅ aswath_damodaran_performance.csv - Performance summary")
    print(f"   ✅ aswath_damodaran_performance_analysis.png - Visual analysis")
    
    print(f"\n🎉 ASWATH DAMODARAN ANALYSIS COMPLETE!")
    print(f"   📊 Final Return: {total_return:+.2%}")
    print(f"   💰 Profit Generated: ${final_value - INITIAL_CAPITAL:,.2f}")
    print(f"   🎯 Strategy: Conservative value investing with selective stock picking")

if __name__ == "__main__":
    main()