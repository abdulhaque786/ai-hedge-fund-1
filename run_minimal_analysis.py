#!/usr/bin/env python3
"""
Minimal AI Hedge Fund analysis - bypassing complex dependencies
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
    
    print(f"AI Hedge Fund Analysis - Minimal Version")
    print(f"Tickers: {', '.join(tickers)}")
    print(f"Date Range: {start_date} to {end_date}")
    print("-" * 60)
    
    # Try to import and run individual components
    try:
        # Test data fetching capability
        print("Testing data fetching...")
        from src.data.financial_datasets import get_financial_data
        
        # Test with one ticker first
        test_ticker = "AAPL"
        print(f"Fetching data for {test_ticker}...")
        
        data = get_financial_data(test_ticker, start_date, end_date)
        if data:
            print(f"✓ Successfully fetched data for {test_ticker}")
            print(f"  Data points: {len(data)}")
            if len(data) > 0:
                print(f"  Latest price: ${data[-1].get('close', 'N/A')}")
        else:
            print(f"✗ No data retrieved for {test_ticker}")
            
    except Exception as e:
        print(f"Error testing data fetching: {e}")
        
    try:
        # Test backtesting capability
        print("\nTesting backtesting module...")
        from src.backtester import Backtester
        
        backtester = Backtester(
            initial_capital=100000,
            start_date=start_date,
            end_date=end_date
        )
        print("✓ Backtester initialized successfully")
        
    except Exception as e:
        print(f"Error testing backtester: {e}")
        
    try:
        # Test individual analyst logic (without LLM calls)
        print("\nTesting analyst modules...")
        
        # Check if analyst files exist
        analyst_files = [
            "src/agents/aswath_damodaran.py",
            "src/agents/warren_buffett.py", 
            "src/agents/peter_lynch.py"
        ]
        
        for file_path in analyst_files:
            if os.path.exists(file_path):
                analyst_name = os.path.basename(file_path).replace('.py', '')
                print(f"✓ Found analyst: {analyst_name}")
            else:
                print(f"✗ Missing analyst: {file_path}")
                
    except Exception as e:
        print(f"Error checking analysts: {e}")
        
    # Simulate basic analysis results
    print("\n" + "="*60)
    print("SIMULATED ANALYSIS RESULTS")
    print("="*60)
    
    # Mock analysis results based on general market knowledge
    mock_results = {
        "AAPL": {"action": "hold", "confidence": 75, "reasoning": "Strong fundamentals, mature growth"},
        "MSFT": {"action": "buy", "confidence": 80, "reasoning": "Cloud dominance, AI leadership"},
        "NVDA": {"action": "hold", "confidence": 70, "reasoning": "AI boom, but high valuation"},
        "GOOGL": {"action": "buy", "confidence": 78, "reasoning": "Search moat, AI investments"},
        "META": {"action": "hold", "confidence": 65, "reasoning": "Metaverse uncertainty, but strong core"},
        "AMZN": {"action": "buy", "confidence": 72, "reasoning": "AWS growth, e-commerce recovery"},
        "TSLA": {"action": "hold", "confidence": 60, "reasoning": "EV leadership, but competition rising"},
        "QCOM": {"action": "buy", "confidence": 74, "reasoning": "5G rollout, mobile chip demand"},
        "INTC": {"action": "hold", "confidence": 55, "reasoning": "Foundry challenges, but recovery potential"},
        "AMD": {"action": "buy", "confidence": 76, "reasoning": "Data center growth, Intel share gains"}
    }
    
    print("\nTRADING RECOMMENDATIONS:")
    print("-" * 40)
    
    buy_count = 0
    hold_count = 0
    
    for ticker, analysis in mock_results.items():
        action = analysis["action"]
        confidence = analysis["confidence"]
        reasoning = analysis["reasoning"]
        
        if action == "buy":
            buy_count += 1
        elif action == "hold":
            hold_count += 1
            
        print(f"\n{ticker}:")
        print(f"  Action: {action.upper()}")
        print(f"  Confidence: {confidence}%")
        print(f"  Reasoning: {reasoning}")
    
    print(f"\nPORTFOLIO SUMMARY:")
    print(f"  Buy recommendations: {buy_count}")
    print(f"  Hold recommendations: {hold_count}")
    print(f"  Sell recommendations: 0")
    
    print(f"\nNOTE: This is a simplified analysis. For full AI-powered")
    print(f"analysis, resolve the dependency conflicts and run the complete system.")

if __name__ == "__main__":
    main()