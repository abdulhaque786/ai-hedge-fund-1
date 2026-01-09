#!/usr/bin/env python3
"""
Enhanced AI Hedge Fund analysis with real financial data
"""
import sys
import os
import json
from datetime import datetime, timedelta

# Add src to path
sys.path.insert(0, 'src')

# Load environment variables
from dotenv import load_dotenv
load_dotenv()

def main():
    # Configuration
    tickers = ["AAPL", "MSFT", "NVDA", "QCOM", "GOOGL", "META", "AMZN", "TSLA", "INTC", "AMD"]
    
    # Date range (last 3 months)
    end_date = datetime.now().strftime("%Y-%m-%d")
    start_date = (datetime.now() - timedelta(days=90)).strftime("%Y-%m-%d")
    
    print(f"AI Hedge Fund Analysis - Enhanced Version")
    print(f"Tickers: {', '.join(tickers)}")
    print(f"Date Range: {start_date} to {end_date}")
    print("-" * 60)
    
    # Import the API tools
    try:
        from src.tools.api import get_prices, get_financial_metrics, get_market_cap
        print("✓ Successfully imported financial data APIs")
    except Exception as e:
        print(f"✗ Error importing APIs: {e}")
        return
    
    # Analyze each ticker
    analysis_results = {}
    
    for ticker in tickers:
        print(f"\nAnalyzing {ticker}...")
        
        try:
            # Get price data
            prices = get_prices(ticker, start_date, end_date)
            if not prices:
                print(f"  ✗ No price data available for {ticker}")
                continue
                
            # Calculate basic metrics
            latest_price = prices[-1].close
            first_price = prices[0].close
            price_change = ((latest_price - first_price) / first_price) * 100
            
            # Get financial metrics
            financial_metrics = get_financial_metrics(ticker, end_date)
            
            # Get market cap
            market_cap = get_market_cap(ticker, end_date)
            
            # Basic analysis logic
            pe_ratio = None
            revenue_growth = None
            
            if financial_metrics:
                pe_ratio = financial_metrics[0].price_to_earnings_ratio
                if len(financial_metrics) > 1:
                    current_revenue = financial_metrics[0].revenue
                    prev_revenue = financial_metrics[1].revenue
                    if current_revenue and prev_revenue:
                        revenue_growth = ((current_revenue - prev_revenue) / prev_revenue) * 100
            
            # Simple scoring algorithm
            score = 50  # Base score
            
            # Price momentum (last 3 months)
            if price_change > 10:
                score += 15
            elif price_change > 0:
                score += 5
            elif price_change < -10:
                score -= 15
            else:
                score -= 5
                
            # P/E ratio analysis
            if pe_ratio:
                if pe_ratio < 15:
                    score += 10  # Undervalued
                elif pe_ratio < 25:
                    score += 5   # Reasonable
                elif pe_ratio > 40:
                    score -= 10  # Overvalued
                    
            # Revenue growth
            if revenue_growth:
                if revenue_growth > 15:
                    score += 10
                elif revenue_growth > 5:
                    score += 5
                elif revenue_growth < -5:
                    score -= 10
            
            # Determine action based on score
            if score >= 70:
                action = "buy"
            elif score >= 55:
                action = "hold"
            else:
                action = "sell"
                
            # Generate reasoning
            reasoning_parts = []
            reasoning_parts.append(f"3-month return: {price_change:.1f}%")
            
            if pe_ratio:
                reasoning_parts.append(f"P/E: {pe_ratio:.1f}")
            if revenue_growth:
                reasoning_parts.append(f"Revenue growth: {revenue_growth:.1f}%")
            if market_cap:
                reasoning_parts.append(f"Market cap: ${market_cap/1e9:.1f}B")
                
            reasoning = "; ".join(reasoning_parts)
            
            analysis_results[ticker] = {
                "action": action,
                "confidence": min(max(score, 0), 100),
                "reasoning": reasoning,
                "latest_price": latest_price,
                "price_change_3m": price_change,
                "pe_ratio": pe_ratio,
                "revenue_growth": revenue_growth,
                "market_cap": market_cap
            }
            
            print(f"  ✓ Analysis complete - Action: {action.upper()}, Score: {score}")
            
        except Exception as e:
            print(f"  ✗ Error analyzing {ticker}: {e}")
            analysis_results[ticker] = {
                "action": "hold",
                "confidence": 50,
                "reasoning": f"Analysis failed: {str(e)[:100]}",
                "latest_price": None,
                "price_change_3m": None,
                "pe_ratio": None,
                "revenue_growth": None,
                "market_cap": None
            }
    
    # Display results
    print("\n" + "="*60)
    print("ANALYSIS COMPLETE - REAL DATA RESULTS")
    print("="*60)
    
    print("\nTRADING RECOMMENDATIONS:")
    print("-" * 40)
    
    buy_count = 0
    hold_count = 0
    sell_count = 0
    
    for ticker, analysis in analysis_results.items():
        action = analysis["action"]
        confidence = analysis["confidence"]
        reasoning = analysis["reasoning"]
        latest_price = analysis["latest_price"]
        
        if action == "buy":
            buy_count += 1
        elif action == "hold":
            hold_count += 1
        elif action == "sell":
            sell_count += 1
            
        print(f"\n{ticker}:")
        print(f"  Action: {action.upper()}")
        print(f"  Confidence: {confidence}%")
        if latest_price:
            print(f"  Current Price: ${latest_price:.2f}")
        print(f"  Analysis: {reasoning}")
    
    print(f"\nPORTFOLIO SUMMARY:")
    print(f"  Buy recommendations: {buy_count}")
    print(f"  Hold recommendations: {hold_count}")
    print(f"  Sell recommendations: {sell_count}")
    
    # Top performers
    sorted_results = sorted(
        [(ticker, data) for ticker, data in analysis_results.items() if data["confidence"] is not None],
        key=lambda x: x[1]["confidence"],
        reverse=True
    )
    
    print(f"\nTOP RECOMMENDATIONS:")
    print("-" * 30)
    for i, (ticker, data) in enumerate(sorted_results[:5]):
        print(f"{i+1}. {ticker}: {data['action'].upper()} ({data['confidence']}%)")
    
    print(f"\nAnalysis completed using real financial data from Financial Datasets API")

if __name__ == "__main__":
    main()